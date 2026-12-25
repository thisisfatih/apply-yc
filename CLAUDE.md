# apply-yc Plugin

Zero-load toolkit for helping founders write, audit, demo, and fill YC applications that get interviews. Works in Claude Code, Cursor, OpenAI Codex CLI, Google Antigravity (`agy`), and GitHub Copilot.

## Skills

- `skills/onboarding/SKILL.md` - routes founders to the fastest path
- `skills/auto-ingest/SKILL.md` - scans repo + website + optional Stripe/bank/LinkedIn/prior-app exports to pre-fill ~75% of `FOUNDER_PROFILE`
- `skills/founder-profile/SKILL.md` - Fast-Track (5-8 questions) or full discovery + angle analysis
- `skills/yc-application/SKILL.md` - router + core principles. 9 workflow modes:
  1. Draft from scratch
  2. Critique existing draft (partner pass + Anti-AI-Slop voice pass)
  3. Stuck on one question
  4. Video & demo prep (routes to `video-demo`)
  5. Interview prep
  6. Reapplying
  7. Strategic context (RFS, deal terms, Paxel, partners)
  8. Post-submission milestone update
  9. 1-shot 10-minute rapid-fire partner stress test
- `skills/video-demo/SKILL.md` - 60s unscripted founder video shot card, local `ffmpeg` video auditor, Playwright auto-demo recorder
- `skills/form-fill/SKILL.md` - Playwright human-in-the-loop form filler

Reference files in `skills/yc-application/references/` - load only the relevant one per mode.

## Principles

- Zero-load first: scan repo/website/exports before asking manual questions.
- Default to drafting actual answers, not advice. Founder is on deadline.
- No marketing-speak or AI-slop. Match founder's real voice (`voice_sample`). Flag and rewrite.
- No fabricated metrics. Use `TBD` or `[USERS]`.
- No em dash. Hyphens or rephrase.
- Never AI-generate the 1-minute founder video (no avatars, TTS, or verbatim script).
- Honesty over polish. Partner-level directness.
- Grounded in real accepted applications (Dropbox S07, DoorDash S13, GitLab W15, Razorpay W15, Flex S16, OpenPhone S18, Basedash S20, PostHog/Supabase W20) and rejection postmortems.

## Versioning Rule

When bumping the plugin version, update ALL FIVE in the same commit - they must always match:

1. `.claude-plugin/plugin.json` -> `"version": "X.Y.Z"`
2. `.antigravity-plugin/plugin.json` -> `"version": "X.Y.Z"`
3. `.claude-plugin/marketplace.json` -> `plugins[0].version`
4. `README.md` -> badge `https://img.shields.io/badge/version-X.Y.Z-green`
5. `CHANGELOG.md` -> new `## [X.Y.Z] - YYYY-MM-DD` section

Never let these diverge. `python3 scripts/check_facts.py` enforces all five.

## Maintenance

See `docs/sources.md` for citation URLs and refresh schedule.
See `CHANGELOG.md` for version history.
