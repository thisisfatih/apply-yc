# apply-yc (GitHub Copilot Instructions)

This repository is the **apply-yc** zero-load Y Combinator application toolkit. Follow `AGENTS.md` and load the relevant skill file from `skills/<name>/SKILL.md` on demand when a founder asks for help applying to Y Combinator.

## Workflow Routing

1. **Founder pastes a repo, website, or CSV/PDF export** -> Read `skills/auto-ingest/SKILL.md` and run `python3 skills/auto-ingest/scripts/scan_repo.py <path-or-url> --out .temp/auto-ingest-repo.json` (plus `skills/auto-ingest/scripts/parse_connectors.py` for any Stripe/bank CSV or prior YC app). Pre-fills ~75% of `FOUNDER_PROFILE` before asking manual questions.
2. **Discovery & Angle Analysis** -> Read `skills/founder-profile/SKILL.md` (5-8 question Fast-Track after `auto-ingest`, or full discovery for idea-stage founders). Write output to `.temp/founder-profile.md`.
3. **Drafting, Partner Critique, Reapply, Post-Submit Update, 1-Shot Interview Drill** -> Read `skills/yc-application/SKILL.md` and load ONLY the relevant reference file from `skills/yc-application/references/`. Write drafts to `.temp/yc-application-draft.md`.
4. **Founder Video (1-min) & Product Demo (3-min)** -> Read `skills/video-demo/SKILL.md`. NEVER AI-generate the founder video (no avatars, no synthetic TTS, no verbatim scripts). Generate a 4-bullet unscripted 60s shot card, audit raw takes with `python3 skills/video-demo/scripts/audit_video.py`, and auto-record working product demos with `node skills/video-demo/scripts/record_demo.mjs`.
5. **Human-in-the-Loop Form Fill** -> Read `skills/form-fill/SKILL.md` (Playwright MCP required; founder approves screenshots and clicks all Save/Submit buttons).

## Non-Negotiable Rules

- Draft actual answers, not generic advice.
- Never fabricate metrics, revenue, or dates (use `TBD`). Never read `.env` or secret files.
- No em dashes, no marketing buzzwords, and no AI-slop (*delve, seamless, leverage, revolutionize, transform, AI-powered platform*). Match the founder's real voice (`voice_sample`).
- Check today's date against `skills/yc-application/references/yc-context.md` before giving batch or deadline advice.
- Never click Save, Submit, or Next on `apply.ycombinator.com`.
