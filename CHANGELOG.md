# Changelog

All notable changes to this project will be documented in this file.
This project adheres to [Semantic Versioning](https://semver.org) and [Keep a Changelog](https://keepachangelog.com).

## [Unreleased]

## [2.0.0] - 2026-12-25

### Added

- **`auto-ingest` skill (`skills/auto-ingest/`):** Zero-load YC intake that scans a local or GitHub repo (`scripts/scan_repo.py`), crawls the company website, parses optional Stripe/Paddle/LemonSqueezy revenue CSVs, Mercury/bank CSVs, LinkedIn/resume exports, and prior YC apps (`scripts/parse_connectors.py`), redacts secrets from coding agent session exports, auto-researches 4-6 competitors, extracts a founder `voice_sample`, and pre-fills ~75% of `FOUNDER_PROFILE` before asking only 5-8 human-only questions.
- **`video-demo` skill (`skills/video-demo/`):** Enforces YC's authenticity rule (never AI-generating the 1-minute founder video), generates 4-bullet unscripted 60s shot cards, audits raw founder takes locally via `ffmpeg`/`ffprobe` (`scripts/audit_video.py`), and auto-records 45-90s working product demos via Playwright (`scripts/record_demo.mjs`).
- **`rejected-patterns.md`:** Ground-truth rejection postmortems (Buffer S11, Basedash pre-S20, before/after reapplication diffs), 6 repeatable rejection triggers, and a YC partner tips digest (Garry Tan, Jared Friedman, Harj Taggar, Diana Hu, Brad Flora, Gustaf Alstromer, Tom Blomfield, Pete Koomen, Aaron Epstein, Dalton Caldwell, Michael Seibel).
- **Workflow modes 8 & 9 in `yc-application`:** Post-submission milestone update generator (git + traction delta) and a 1-shot 10-minute rapid-fire partner stress test (strictly capped at 1 run).
- **Multi-platform support (Cursor, OpenAI Codex CLI, Google Antigravity `agy`, GitHub Copilot):** Added `AGENTS.md`, `.agents/skills.json`, `.antigravity-plugin/plugin.json`, `.cursor/rules/apply-yc.mdc`, `.github/copilot-instructions.md`, and universal installer `scripts/install.sh` (`--all`, `--cursor`, `--codex`, `--agy`, `--copilot`, `--claude`, `--project`).
- **4 new evals** in `evals/evals.json` covering `auto-ingest`, `video-demo`, Anti-AI-Slop critique, and post-submission updates (15 evals across all 6 skills).

### Changed

- **`successful-applications.md`:** Expanded from 2 to 8+ annotated accepted applications (added OpenPhone S18, Flex S16, GitLab W15, Razorpay W15, DoorDash S13, PostHog W20, Supabase W20, Mintlify W22, Resend W23).
- **`critique-rubric.md`:** Added Anti-AI-Slop & Founder Voice Audit, Retention-Over-Signups check (Gustaf/OpenPhone rule), and Thin-Wrapper / Frontier-Lab Survival check (Jared Friedman rule).
- **`yc-context.md`:** Documented verified Paxel (`paxel.ycombinator.com`) local Docker builder report mechanics while keeping opt-in strictly up to the founder.
- **`founder-profile` & `onboarding`:** Added Fast-Track Micro-Interview mode when `.temp/auto-ingest.md` is present, plus `voice_sample` and `paxel_token` profile fields.
- **`scripts/check_facts.py`:** Whitelisted `rejected-patterns.md` for historical batch citations and added `.antigravity-plugin/plugin.json` to version sync checks.

## [1.1.0] - 2026-12-25

### Changed

- Refreshed YC facts from ycombinator.com: open batch is Spring 2027 (on-time deadline February 22, 2027), 2027 application calendar added, Winter 2027 RFS list, two new General Partners.
- Batch names and deadlines now live only in `yc-context.md`; other skill files point to it and check today's date first.
- `founder-profile` records a `target_batch`; `form-fill` refuses a passed one and re-checks field selectors before filling.

### Verified

- Main-form text field names match the live form (2026-12-25). No coding agent session upload or category `select` showed.

### Added

- `scripts/check_facts.py` and CI step: version sync (including `marketplace.json`), single-sourced batch facts, frontmatter check; weekly run fails on stale facts.
- `skills/form-fill/scripts/dump-form-fields.js`: list form fields without reading values.

### Fixed

- Invalid YAML frontmatter in `yc-application` and `onboarding` skills.
- $375k SAFE was described as capped; it is uncapped.
- Reapply statistic corrected from 30% to about half.
- A field-map snippet that printed typed form values was removed.
- Founder video guidance no longer says to use an unlisted YouTube link.
- `marketplace.json` version was stuck at 0.3.0.

## [1.0.1] - 2026-07-26

### Changed

- Refreshed live YC batch data: current cycle is **Fall 2026**, on-time deadline **July 27, 2026 8pm PT** (decisions by Aug 28, 2026). Previous Summer 2026 / May 4 deadline superseded.
- `yc-context.md`: replaced Spring 2026 RFS list (10 themes) with Fall 2026 RFS list (13 themes) - full rotation, notable shift toward defense/hard-tech/physical-world RFSs, several authored by non-partners.
- `yc-context.md`: refreshed partner roster from ycombinator.com/people - split into Managing Partners (Friedman, Hu, Taggar) and General Partners (14 names); flagged Caldwell, Seibel, Migicovsky, Hariharan as no longer on the active roster, Livingston now listed as "Founder, Retired."
- `yc-context.md`: added "house model" batch-structure detail (small autonomous company groups, weekly GP meetings, weekly dinners).
- `application-questions.md`, `SKILL.md`: updated batch references from Summer 2026 to Fall 2026; softened the AI-tooling question claims to "presumed still live, verify at the form" since the live form sits behind login.
- `docs/sources.md`: logged the July 26, 2026 refetch and updated refresh/staleness notes.

## [1.0.0] - 2026-04-28

### Changed

- Version bump to 1.0.0: first full end-to-end real application session completed. Plugin used to fill a live YC Summer 2026 application from scratch.

## [0.9.2] - 2026-04-28

### Added

- `skills/form-fill/references/field-map.md`: pre-mapped selectors for all YC Summer 2026 form fields (textarea names, input names, toggle label IDs). Eliminates trial-and-error field discovery during form fill.
- `.temp/` added to `.gitignore`: working draft files no longer tracked.

### Changed

- `form-fill`: autonomous browser init -- Claude navigates to the form, pauses only for login. No longer asks the founder to open or navigate the browser manually.
- `form-fill`: batch-fill rule -- fill entire sections before asking for review. No field-by-field confirmations.
- `form-fill`: all working notes and status go to `.temp/form-fill-status.md`, not terminal.
- `yc-application`: draft answers go to `.temp/yc-application-draft.md`. Terminal shows status lines and inline only for highest-stakes answers (pitch, impressive thing).
- `founder-profile`: FOUNDER_PROFILE block written to `.temp/founder-profile.md`. Terminal shows 3-bullet summary only.

## [0.9.1] - 2026-04-26

### Added

- README badges: version, license, platform

## [0.3.0] - 2026-04-26

### Added

- `founder-profile` skill: full discovery-first intake before any drafting or form interaction
- `onboarding` skill: routes founders based on situation (first-time, reapplicant, has draft, stuck, got interview)
- `form-fill` skill: Playwright-based human-in-the-loop form fill - Claude fills every field, founder approves each section, founder clicks all buttons
- 5 reapplication scenarios (A-E) covering same idea/more progress, pivot, new co-founders, new company, mixed team - consistent across `founder-profile` and `reapplying.md`
- Summer 2026 new form questions: tech stack + AI coding tools (Progress section), optional coding agent session upload (experimental - explicitly mentions Claude Code and Cursor)
- All conditional form fields documented from live form testing: users/revenue/legal entity/investment reveal flows
- Co-founder invite mechanics confirmed: email required, 10% equity minimum, "how long known + met in person?" appears immediately
- `yc-context.md`: Michael Seibel departure (March 2025), AI coding tool fluency as YC priority #5 for Summer 2026
- `application-questions.md`: restructured to match real Summer 2026 form (founder profile sub-pages vs main form), all conditional fields with exact rubrics

### Changed

- `form-fill` skill: complete rewrite to match real form structure - founder profile sub-pages contain wildcard hack + impressive thing (not Company section as previously documented)
- `application-questions.md`: restructured from legacy section labels (A/B/C/D/E/F) to actual form sections (Founder Profile, Founders, Company, Progress, Idea, Equity, Curious, Batch Preference)
- Equity ownership confirmed as free-text field ("Name (Title) X%"), not a structured table
- Revenue conditional: 6-month table auto-labeled with last 6 calendar months + revenue sources + growth notes fields

### Fixed

- `.playwright-mcp/` added to `.gitignore` - prevents live session snapshots with personal application data from being committed
- Em dash sweep across all skill files for CI compliance

## [0.2.0] - 2026-04-26

### Added

- `founder-profile` skill: structured discovery phase before any form interaction
- `form-fill` skill: initial Playwright-based form auto-fill with human-in-the-loop approval
- GitHub Actions CI: SKILL.md line count, description length, em dash check, JSON validation, frontmatter presence
- Branch protection: 1 required PR approval on `main`
- Quarterly remote agent routine for YC context refresh (batch deadlines, RFS, deal terms, partner roster)

### Changed

- Rebuilt workflow for maximum acceptance rate: discovery first, gatekeeping questions before form, critique before submit
- README: full flow explanation with ASCII diagram

## [0.1.0] - 2026-04-26

### Added

- Initial release of `yc-application` skill with 7 workflow modes: draft, critique, stuck, video, interview, reapplying, strategic context
- 7 reference files with question rubrics, critique framework, interview prep, reapplying guide, successful applications (Dropbox S07, Basedash S20), video guidelines, and YC context
- Evaluation suite: 5 test cases + 3 real accepted application inputs (Flex S16, OpenPhone S18, Muse W12)
- Output formatting conventions and source refresh schedule in `docs/`
- Build script for `.skill` artifact packaging

---
> Changelog maintained automatically by [🐘 elephant](https://github.com/tonone-ai/elephant) -- keep your changelog up to date without the manual work.
