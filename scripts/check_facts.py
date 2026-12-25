#!/usr/bin/env python3
"""Fail on drift that has bitten this repo; report stale YC facts.

Stale facts only warn, so a passing deadline does not block unrelated PRs.
With --strict (the scheduled CI run) they fail.
"""
import argparse
import datetime as dt
import glob
import json
import re
import sys

CONTEXT = "skills/yc-application/references/yc-context.md"
MAX_AGE_DAYS = 120  # the longest gap between deadlines is 105 days
# Past applications name the batch they got into; that never goes stale.
# A batch name ("Fall 2027") or a written-out date ("February 22, 2027").
CYCLE_FACT = re.compile(
    r"\b(?:(?:spring|summer|fall|winter) 20[2-9]\d"
    r"|(?:january|february|march|april|may|june|july|august|september|october|november|december)"
    r" \d{1,2}, 20[2-9]\d)\b",
    re.I,
)
HISTORICAL = (
    "skills/yc-application/references/successful-applications.md",
    "skills/yc-application/references/rejected-patterns.md",
)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def found(pattern, text, what):
    match = re.search(pattern, text, re.M)
    if not match:
        sys.exit(f"FAIL: cannot find {what}")
    return match.group(1)


def versions():
    market = json.loads(read(".claude-plugin/marketplace.json"))
    return {
        "plugin.json": json.loads(read(".claude-plugin/plugin.json"))["version"],
        "antigravity plugin.json": json.loads(read(".antigravity-plugin/plugin.json"))["version"],
        "marketplace.json": market["plugins"][0]["version"],
        "README badge": found(r"badge/version-([\d.]+)-", read("README.md"), "README badge"),
        "CHANGELOG": found(r"^## \[(\d[\d.]*)\]", read("CHANGELOG.md"), "CHANGELOG version"),
    }


def errors():
    out = []
    v = versions()
    if len(set(v.values())) > 1:
        out.append(f"versions differ: {v}")
    allowed = (CONTEXT, *HISTORICAL)
    for path in glob.glob("skills/**/*.md", recursive=True):
        if path not in allowed:
            for hit in CYCLE_FACT.findall(read(path)):
                out.append(f"{path}: '{hit}' belongs only in {CONTEXT}")
    for path in glob.glob("skills/*/SKILL.md"):
        desc = found(r"^description: (.*)$", read(path), f"description in {path}")
        if desc[:1] not in "\"'>|" and ": " in desc:
            out.append(f"{path}: unquoted description contains ': ' (invalid YAML)")
    return out


def stale(today):
    text = read(CONTEXT)
    verified = dt.date.fromisoformat(found(r"last-verified: (\S+) ", text, "last-verified"))
    batch = found(r"\*\*Open batch: (\w+ \d{4})\.", text, "open batch")
    calendar = {
        name: dt.date.fromisoformat(day)
        for name, day in re.findall(r"^\| (\w+ \d{4}) \| (\d{4}-\d\d-\d\d) \|", text, re.M)
    }
    if batch not in calendar:
        sys.exit(f"FAIL: open batch {batch} is not in the application calendar")
    out = []
    if today > calendar[batch]:
        out.append(f"{batch} deadline {calendar[batch]} has passed")
    if (today - verified).days > MAX_AGE_DAYS:
        out.append(f"facts last verified {verified}, over {MAX_AGE_DAYS} days ago")
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="stale facts fail")
    parser.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    args = parser.parse_args()
    bad, old = errors(), stale(args.today)
    for message in bad:
        print(f"FAIL: {message}")
    for message in old:
        print(f"{'FAIL: ' if args.strict else '::warning::'}{message}")
    if bad or (old and args.strict):
        sys.exit(1)
    print("OK: repo facts consistent")
