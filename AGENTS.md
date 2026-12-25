# apply-yc

> Works natively in **Claude Code**, **Cursor**, **OpenAI Codex CLI**, **Google Antigravity (`agy`)**, and **GitHub Copilot**.
>
> **Disclaimer:** Independent open-source project - not affiliated with or endorsed by Y Combinator. Just a founder trying to help other founders.

Zero-load Y Combinator application toolkit. Paste a repo + website (plus optional Stripe/bank CSV, LinkedIn PDF, or prior YC app) to pre-fill ~75% of your application from verified facts, draft partner-grade answers in your own voice, audit your 60s founder video, auto-record a Playwright product demo, and optionally auto-fill `apply.ycombinator.com`.

## Skills (run in order)

| Skill | Path | When to load |
|---|---|---|
| `apply-yc-onboarding` | `skills/onboarding/SKILL.md` | First open, "how does this work", or routing a new founder |
| `auto-ingest` | `skills/auto-ingest/SKILL.md` | Founder shares a repo path/URL, website, Stripe/bank CSV, LinkedIn PDF, or prior YC app |
| `founder-profile` | `skills/founder-profile/SKILL.md` | Discovery (5-8 question Fast-Track after `auto-ingest`, or full discovery for idea-stage) + Angle Analysis |
| `yc-application` | `skills/yc-application/SKILL.md` | Drafting, partner critique + Anti-AI-Slop voice pass, reapplying, RFS/context, post-submit updates, 1-shot interview drill |
| `video-demo` | `skills/video-demo/SKILL.md` | 60s unscripted founder video shot card, local `ffmpeg` video auditor, Playwright auto-demo recorder |
| `form-fill` | `skills/form-fill/SKILL.md` | Playwright human-in-the-loop autofill for `apply.ycombinator.com` (founder approves screenshots and clicks Submit) |

## Non-negotiable rules

- **Zero-load first:** If the founder has a repo or website, run `auto-ingest` (`skills/auto-ingest/scripts/scan_repo.py`) before asking manual discovery questions.
- **Draft actual answers, not advice.** Write drafts to `.temp/yc-application-draft.md` and profiles to `.temp/founder-profile.md`.
- **Never fabricate metrics or dates.** Use `TBD` for unknowns; never read `.env` or secret files.
- **No AI-slop or em dashes.** Match the founder's real voice (`voice_sample`). Flag and rewrite buzzwords (*delve, seamless, leverage, revolutionize, transform, AI-powered platform*).
- **Never AI-generate the 1-minute founder video.** No AI avatars, no TTS, no word-for-word scripts. Only automate the **product demo** (Playwright) and **video audit** (`audit_video.py`).
- **Single-sourced batch facts:** Read `skills/yc-application/references/yc-context.md` and check today's date before giving deadline or batch advice.
- **Human-in-the-loop submission:** Never click Save, Submit, or Next on `apply.ycombinator.com`.

## Helper scripts

- `python3 skills/auto-ingest/scripts/scan_repo.py <repo-path-or-url> --out .temp/auto-ingest-repo.json`
- `python3 skills/auto-ingest/scripts/parse_connectors.py --revenue-csv ... --bank-csv ... --prior-app ...`
- `python3 skills/video-demo/scripts/audit_video.py <video.mp4> [--transcript <txt>]`
- `node skills/video-demo/scripts/record_demo.mjs --flow .temp/demo-flow.json --out .temp/product-demo.mp4`
- `python3 scripts/check_facts.py`
