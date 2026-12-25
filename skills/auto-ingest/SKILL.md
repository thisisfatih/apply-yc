---
name: auto-ingest
description: Zero-load YC application intake. Trigger when a founder pastes a GitHub repo, local project path, website URL, Stripe/bank CSV, LinkedIn PDF, or prior YC application, or says "apply with this repo", "scan my repo", "auto-fill from my repo", or "minimum effort". Pre-fills roughly 75% of FOUNDER_PROFILE from verified sources and hands off to founder-profile for a 5-8 question micro-interview.
---

# Auto-Ingest - Zero-Load YC Intake

Turn a founder's existing artifacts (repo + website + optional exports) into a verified, pre-populated `.temp/founder-profile.md` before asking a single repetitive question. Never fabricate metrics; every auto-filled field cites its source, and everything unknown stays `TBD`.

## What the founder can drop in

Ask once, in 3 lines:

> Drop whatever you already have (repo + website is enough to start):
> - **Repo** (local path or GitHub URL) + **Website / Live Product URL**
> - **Optional:** Stripe/Paddle/LemonSqueezy CSV, Mercury/bank CSV, LinkedIn PDF or resume, prior YC application file, X/Twitter handle

Never force the optional items. Start scanning immediately with whatever they gave.

---

## Step 1: Scan the repository

Run the local scanner script (zero dependencies, never reads `.env` or secret values):

```bash
python3 skills/auto-ingest/scripts/scan_repo.py <local-path-or-github-url> --out .temp/auto-ingest-repo.json
```

What this extracts automatically:
- `tech_stack` - languages, frameworks, databases, infra, AI model SDKs, and AI coding tool signals (`CLAUDE.md`, `.cursorrules`, `.agents/`, `.codex/`, Copilot)
- `working_duration` and `how_far_along` - first commit date, total commits, commits in last 30/90 days, release tags, shipping velocity
- `who_writes_code` - `git shortlog -sn` contributor share (flags immediately if non-founders wrote major code)
- `voice_sample` - founder's natural writing style from `README.md` and commit messages (used later so answers never sound AI-generated)
- `coding_sessions_detected` - checks whether Claude Code / Cursor / Codex logs exist locally and notes optional `paxel.ycombinator.com` builder report readiness

If `gh` CLI is available and the founder shared a GitHub username/URL, optionally check pinned repos and star counts for `things_built` and `github_url`.

---

## Step 2: Crawl the website and live product

If a website or product URL was provided, fetch the homepage plus `/pricing`, `/docs`, `/changelog`, and `/about` (using web fetch or Playwright if JS-rendered):

- Extract `company_name`, initial plain-English `product_description`, pricing tiers for `monetization`, and live `demo_url`
- Flag broken links, placeholder copy, or empty states right away
- Capture any founder bios, social links (`twitter_url`, `linkedin_url`, `personal_website`), or press/grants on `/about`

---

## Step 3: Parse optional connectors (if provided)

Run the connector parser on any dropped files:

```bash
python3 skills/auto-ingest/scripts/parse_connectors.py \
  --revenue-csv <stripe-or-paddle.csv> \
  --bank-csv <mercury.csv> \
  --prior-app <old-yc-app.md> \
  --out .temp/auto-ingest-connectors.json
```

What this extracts automatically:
- **Revenue CSV (Stripe / Paddle / LemonSqueezy / generic):** exact 6-month non-cumulative USD revenue table (oldest first, `0` for zero months), `users_paying`, `top_customer_and_amount`, and MoM growth rate
- **Bank CSV (Mercury / Brex / generic):** `money_in_bank_usd`, 3-month average `monthly_burn_usd`, and estimated `runway`
- **Prior YC application:** previous batch, prior idea, prior metrics -> ready for automatic `reapply_change` delta
- **LinkedIn PDF / Resume / personal site text:** read directly to pre-fill `education`, `work_history`, `location_current`, `competitions_awards`, and candidate achievements for `most_impressive_thing`

If the founder wants to attach a Claude Code (`/export`) or Cursor coding agent session, run the secret redactor first:

```bash
python3 skills/auto-ingest/scripts/parse_connectors.py --sanitize-session <session.md> --out .temp/session-clean.md
```

---

## Step 4: Auto-research competitors

Using web search grounded in the extracted product description:
- Identify **4-6 real competitors**: 2-3 direct startups, 1-2 major incumbents, and the painful manual/status-quo workaround (e.g. spreadsheets, email, agencies)
- Note each competitor's positioning or pricing in 1 line
- Save to `.temp/auto-ingest.md` so the founder only needs to confirm and supply their "earned secret" (what competitors get wrong)

---

## Step 5: Write `.temp/auto-ingest.md` and pre-fill `.temp/founder-profile.md`

1. Write a concise summary of all extracted facts (with `[VERIFIED: git]`, `[VERIFIED: website]`, `[VERIFIED: stripe-csv]`, etc.) to `.temp/auto-ingest.md`.
2. Pre-populate `.temp/founder-profile.md` using the exact `FOUNDER_PROFILE` schema from `skills/founder-profile/SKILL.md`. Leave every unverified field as `TBD` - never guess revenue, equity, co-founder history, or user counts.
3. In the terminal, output ONLY a compact status summary (under 15 lines):
   - Fields auto-filled (count + highlights: stack, shipping velocity, pricing, revenue if connected, competitors drafted)
   - Red flags spotted early (e.g. single non-founder author in git, broken website, thin-wrapper risk)
   - The exact short list of remaining human-only questions (typically 5-8 items)

---

## Step 6: Hand off to `founder-profile` (Fast-Track Mode)

Invoke `founder-profile` in **Fast-Track Micro-Interview** mode. Tell it `.temp/auto-ingest.md` and `.temp/founder-profile.md` are ready so it skips every already-verified field and only asks what a repo and website cannot know:
1. Prior YC application history (Phase 0 reapply check - unless parsed from prior app)
2. Active users, retention/daily usage, and revenue (skipped if Stripe/analytics connected)
3. Founder origin story & earned secret ("why this idea, why you, what competitors miss")
4. Hardest achievement outside this startup (`most_impressive_thing`) + non-computer system hack (`wildcard_hack`)
5. Co-founder relationship & shared project (if >1 founder) + equity split, legal entity, cash/burn/runway (skipped if bank/cap table connected)
6. 1-3 other ideas considered + why YC + target batch confirmation

## Hard rules

- Never read `.env`, private keys, credentials, or customer PII files inside a founder's repo.
- Never fabricate a single metric or date. If it isn't in git, the site, or a connector export, write `TBD`.
- Never dump raw JSON or long markdown tables to the terminal; write to `.temp/` and print a tight summary.
