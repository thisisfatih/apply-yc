#!/usr/bin/env python3
"""Parse optional founder exports (Stripe/Paddle CSV, Bank CSV, prior YC app)
and redact secrets from coding agent session transcripts.

Zero external dependencies (Python 3 stdlib only).
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path

DATE_FORMATS = (
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%d %H:%M",
    "%Y-%m-%dT%H:%M:%S",
    "%Y-%m-%d",
    "%m/%d/%Y",
    "%d/%m/%Y",
    "%Y/%m/%d",
)

SECRET_PATTERNS = [
    (re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b"), "[REDACTED_API_KEY]"),
    (re.compile(r"\bsk_live_[A-Za-z0-9]{16,}\b"), "[REDACTED_STRIPE_KEY]"),
    (re.compile(r"\bsk_test_[A-Za-z0-9]{16,}\b"), "[REDACTED_STRIPE_TEST_KEY]"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"), "[REDACTED_GITHUB_TOKEN]"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "[REDACTED_AWS_KEY]"),
    (re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"), "[REDACTED_SLACK_TOKEN]"),
    (re.compile(r"Bearer\s+[A-Za-z0-9._-]{20,}"), "Bearer [REDACTED_TOKEN]"),
    (
        re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----", re.S),
        "[REDACTED_PRIVATE_KEY]",
    ),
    (
        re.compile(r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*['\"]?[A-Za-z0-9._/-]{12,}['\"]?"),
        r"\1=[REDACTED]",
    ),
]


def parse_date(raw: str) -> dt.date | None:
    s = (raw or "").strip().replace("Z", "").split(".")[0]
    s = re.sub(r"[+-]\d\d:\d\d$", "", s).strip()
    if s.isdigit() and len(s) >= 10:
        try:
            ts = int(s[:10])
            return dt.datetime.fromtimestamp(ts, tz=dt.timezone.utc).date()
        except Exception:
            return None
    for fmt in DATE_FORMATS:
        try:
            return dt.datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    m = re.search(r"(\d{4}-\d{2}-\d{2})", s)
    if m:
        try:
            return dt.date.fromisoformat(m.group(1))
        except ValueError:
            return None
    return None


def parse_float(raw: str) -> float | None:
    if raw is None:
        return None
    cleaned = re.sub(r"[^0-9.-]", "", str(raw).strip())
    if not cleaned or cleaned in ("-", "."):
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def find_col(headers: list[str], candidates: tuple[str, ...]) -> str | None:
    lower_map = {h.lower().strip(): h for h in headers}
    for cand in candidates:
        if cand in lower_map:
            return lower_map[cand]
    for h_low, h_orig in lower_map.items():
        for cand in candidates:
            if cand in h_low:
                return h_orig
    return None


def last_six_months(anchor: dt.date) -> list[str]:
    months = []
    y, m = anchor.year, anchor.month
    for _ in range(6):
        months.append(f"{y:04d}-{m:02d}")
        m -= 1
        if m == 0:
            m = 12
            y -= 1
    months.reverse()
    return months


def parse_revenue_csv(path: Path, today: dt.date) -> dict:
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        date_col = find_col(headers, ("created (utc)", "created date (utc)", "created", "date", "paid_at", "timestamp"))
        amt_col = find_col(headers, ("amount", "total", "gross", "net", "amount_paid", "usd"))
        status_col = find_col(headers, ("status", "state"))
        cust_col = find_col(headers, ("customer email", "customer id", "customer", "email", "name"))
        refund_col = find_col(headers, ("amount refunded", "refunded"))

        if not date_col or not amt_col:
            return {"error": f"Could not detect date/amount columns in {headers}"}

        monthly: collections.Counter[str] = collections.Counter()
        customer_totals: collections.Counter[str] = collections.Counter()
        customer_recent: collections.Counter[str] = collections.Counter()
        valid_rows = 0
        latest_date: dt.date | None = None

        rows = list(reader)
        # Heuristic: Stripe API exports sometimes store cents (integers with no decimal point)
        sample_amts = [str(r.get(amt_col, "")).strip() for r in rows[:50] if r.get(amt_col)]
        looks_like_cents = bool(sample_amts) and all(re.fullmatch(r"\d{3,}", a) for a in sample_amts)

        for row in rows:
            if status_col:
                st = (row.get(status_col) or "").strip().lower()
                if st and st not in ("paid", "succeeded", "complete", "completed", "settled", "true"):
                    continue
            d = parse_date(row.get(date_col, ""))
            amt = parse_float(row.get(amt_col, ""))
            if not d or amt is None or amt <= 0:
                continue
            if looks_like_cents:
                amt /= 100.0
            if refund_col:
                ref = parse_float(row.get(refund_col, "")) or 0.0
                if looks_like_cents:
                    ref /= 100.0
                amt = max(0.0, amt - ref)
            if amt <= 0:
                continue

            ym = f"{d.year:04d}-{d.month:02d}"
            monthly[ym] += amt
            valid_rows += 1
            if not latest_date or d > latest_date:
                latest_date = d
            cust = (row.get(cust_col) or "").strip() if cust_col else ""
            if cust:
                customer_totals[cust] += amt
                if (today - d).days <= 35:
                    customer_recent[cust] += amt

    months = last_six_months(today)
    table = {m: round(monthly.get(m, 0.0), 2) for m in months}
    vals = list(table.values())
    mom = None
    if len(vals) >= 2 and vals[-2] > 0:
        mom = round(100.0 * (vals[-1] - vals[-2]) / vals[-2], 1)

    top_source = customer_recent if customer_recent else customer_totals
    top_cust = top_source.most_common(1)[0] if top_source else None

    return {
        "source_file": str(path),
        "rows_counted": valid_rows,
        "cents_heuristic_applied": looks_like_cents,
        "monthly_revenue_6m_usd": table,
        "has_revenue": any(v > 0 for v in vals),
        "unique_paying_customers_total": len(customer_totals),
        "paying_customers_last_35d": len(customer_recent),
        "top_customer": (
            {"identifier": top_cust[0], "amount_usd": round(top_cust[1], 2)} if top_cust else None
        ),
        "latest_mom_growth_pct": mom,
    }


def parse_bank_csv(path: Path) -> dict:
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        date_col = find_col(headers, ("date", "timestamp", "posted"))
        amt_col = find_col(headers, ("amount", "net", "usd"))
        bal_col = find_col(headers, ("balance", "running balance"))

        if not date_col or not amt_col:
            return {"error": f"Could not detect date/amount columns in {headers}"}

        monthly_out: collections.Counter[str] = collections.Counter()
        monthly_in: collections.Counter[str] = collections.Counter()
        latest_balance: tuple[dt.date, float] | None = None

        for row in reader:
            d = parse_date(row.get(date_col, ""))
            amt = parse_float(row.get(amt_col, ""))
            if not d or amt is None:
                continue
            ym = f"{d.year:04d}-{d.month:02d}"
            if amt < 0:
                monthly_out[ym] += abs(amt)
            else:
                monthly_in[ym] += amt
            if bal_col:
                bal = parse_float(row.get(bal_col, ""))
                if bal is not None and (latest_balance is None or d >= latest_balance[0]):
                    latest_balance = (d, bal)

    recent_months = sorted(set(monthly_out) | set(monthly_in))[-3:]
    avg_gross_burn = (
        round(sum(monthly_out[m] for m in recent_months) / len(recent_months), 2) if recent_months else 0.0
    )
    avg_net_burn = (
        round(sum(monthly_out[m] - monthly_in[m] for m in recent_months) / len(recent_months), 2)
        if recent_months
        else 0.0
    )
    cash = round(latest_balance[1], 2) if latest_balance else None
    runway = round(cash / avg_net_burn, 1) if (cash is not None and avg_net_burn > 0) else None

    return {
        "source_file": str(path),
        "months_analyzed": recent_months,
        "money_in_bank_usd": cash,
        "avg_monthly_gross_burn_usd": avg_gross_burn,
        "avg_monthly_net_burn_usd": avg_net_burn,
        "estimated_runway_months": runway,
    }


def parse_prior_app(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="ignore")
    sections = {}
    current = "preamble"
    buf: list[str] = []
    for line in text.splitlines():
        if line.startswith("#"):
            if buf:
                sections[current] = "\n".join(buf).strip()[:500]
            current = line.lstrip("# ").strip()
            buf = []
        else:
            buf.append(line)
    if buf:
        sections[current] = "\n".join(buf).strip()[:500]
    return {
        "source_file": str(path),
        "char_count": len(text),
        "sections_detected": list(sections.keys())[:25],
        "preview": sections,
    }


def sanitize_session(path: Path, redact_emails: bool) -> tuple[str, int]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    redactions = 0
    for pattern, repl in SECRET_PATTERNS:
        text, n = pattern.subn(repl, text)
        redactions += n
    if redact_emails:
        text, n = re.subn(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", "[REDACTED_EMAIL]", text)
        redactions += n
    return text, redactions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revenue-csv", help="Path to Stripe/Paddle/LemonSqueezy CSV")
    parser.add_argument("--bank-csv", help="Path to Mercury/bank CSV")
    parser.add_argument("--prior-app", help="Path to prior YC application (.md/.txt)")
    parser.add_argument("--sanitize-session", help="Redact secrets from a coding agent session export")
    parser.add_argument("--redact-emails", action="store_true", help="Also redact emails during session sanitize")
    parser.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    parser.add_argument("--out", help="Output path")
    args = parser.parse_args()

    if args.sanitize_session:
        cleaned, count = sanitize_session(Path(args.sanitize_session), args.redact_emails)
        if args.out:
            out_path = Path(args.out)
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(cleaned, encoding="utf-8")
            print(f"OK: sanitized session written to {out_path} ({count} redactions)")
        else:
            print(cleaned)
        return

    report = {}
    if args.revenue_csv:
        report["revenue"] = parse_revenue_csv(Path(args.revenue_csv), args.today)
    if args.bank_csv:
        report["bank"] = parse_bank_csv(Path(args.bank_csv))
    if args.prior_app:
        report["prior_app"] = parse_prior_app(Path(args.prior_app))

    if not report:
        sys.exit("Provide at least one of --revenue-csv, --bank-csv, --prior-app, or --sanitize-session")

    payload = json.dumps(report, indent=2)
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload + "\n", encoding="utf-8")
        print(f"OK: wrote connector parse to {out_path}")
    else:
        print(payload)


if __name__ == "__main__":
    main()
