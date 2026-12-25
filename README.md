# apply-yc

<img src="https://img.shields.io/badge/version-2.0.0-green"> <img src="https://img.shields.io/badge/license-MIT-green"> <img src="https://img.shields.io/badge/platforms-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity%20%7C%20Copilot-blue">

Zero-load Y Combinator application toolkit for **Claude Code**, **Cursor**, **OpenAI Codex CLI**, **Google Antigravity (`agy`)**, and **GitHub Copilot**.

> **Disclaimer:** Independent open-source project - not affiliated with, endorsed by, or sponsored by Y Combinator. Just a founder trying to help other founders.

Paste your **repo + website** (plus optional Stripe/bank CSV, LinkedIn PDF, or prior YC app). `apply-yc` pre-fills ~75% of your profile from verified facts, asks only 5-8 human questions, drafts partner-reviewed answers in your real voice, audits your 1-minute founder video, auto-records a working Playwright product demo, and optionally auto-fills `apply.ycombinator.com`.

Built on Paul Graham's "How to Apply" essay, partner advice (Tan, Friedman, Taggar, Hu, Flora, Alstromer, Blomfield, Koomen, Epstein, Seibel, Caldwell, Livingston), 8+ real accepted applications (Dropbox S07, DoorDash S13, GitLab W15, Razorpay W15, Flex S16, OpenPhone S18, Basedash S20, PostHog/Supabase W20), and real rejection postmortems.

---

## Install

### Claude Code

```bash
claude plugin marketplace add thisisfatih/apply-yc
claude plugin install apply-yc@apply-yc
```

### Cursor, OpenAI Codex CLI, Google Antigravity (`agy`), and GitHub Copilot

Clone once and run the universal installer (or open this repo directly - `AGENTS.md`, `.agents/skills.json`, `.antigravity-plugin/plugin.json`, `.cursor/rules/apply-yc.mdc`, and `.github/copilot-instructions.md` are already wired in):

```bash
git clone https://github.com/thisisfatih/apply-yc.git
cd apply-yc

# Auto-detect installed tools (Cursor, Codex, Antigravity, Copilot, Claude Code)
./scripts/install.sh --all

# Or target a specific tool
./scripts/install.sh --cursor
./scripts/install.sh --codex
./scripts/install.sh --agy
./scripts/install.sh --copilot

# Or wire directly into your startup's repo
./scripts/install.sh --project /path/to/your-startup
```

---

## How it works

Six skills. Minimal founder effort.

### 1. Zero-Load Auto-Ingest - `auto-ingest`

Paste your **repo (local path or GitHub URL) + website URL** (+ optional Stripe/Paddle/LemonSqueezy CSV, Mercury/bank CSV, LinkedIn PDF, or prior YC application).

- **`scripts/scan_repo.py`** - extracts verified tech stack, AI models/SDKs, AI coding tools, git shipping velocity, contributor share (`who_writes_code`), README voice sample, and Paxel readiness (never reads `.env` or secrets).
- **`scripts/parse_connectors.py`** - computes the exact 6-month non-cumulative USD revenue table, paying customers, top customer, cash/burn/runway, prior-application diff, and secret-redacts coding agent session exports.
- **Website + Competitor Scan** - crawls your site/pricing and auto-researches 4-6 real competitors + manual workarounds.

Pre-fills ~75% of `FOUNDER_PROFILE` before asking a single question.

### 2. Fast-Track Discovery - `founder-profile`

Skips everything already verified and runs a tight **5-8 question micro-interview** covering only what a repo and website cannot know (reapply history, origin story & earned secret, hardest achievement outside this startup, non-computer system hack, co-founder story, equity/runway if unconnected).

Outputs an **Angle Analysis** (your 3 strongest YC cards, RFS alignment, and instant-reject risks) before any drafting starts.

### 3. Drafting + Partner Critique - `yc-application`

- **Gatekeeping questions first** - 50-char pitch (3-5 variants), product description (4-second clarity test), and most impressive thing.
- **Partner Critique + Anti-AI-Slop Voice Pass** - checks every answer against `critique-rubric.md` and `rejected-patterns.md`, strips LLM giveaways (*delve, seamless, leverage, revolutionize*), matches your real `voice_sample`, checks retention-over-signups and thin-wrapper survival.
- **Post-Submit Updates & 1-Shot Interview Stress Test** - drafts 3-5 line milestone updates from `git log` + traction deltas, and runs at most one 10-minute rapid-fire partner drill targeting your weak spots.

### 4. Founder Video Coach & Auto-Demo Recorder - `video-demo`

- **Founder Video (1 min):** **Never AI-generated** (YC evaluates raw human clarity and co-founder chemistry). Generates an unscripted 4-bullet 60s shot card and audits your raw `.mp4`/`.mov` take locally via `scripts/audit_video.py` (duration <=60s, file size <=100MB, loudness/clipping, speaking pace, buzzwords).
- **Product Demo (up to 3 min):** **Auto-recorded via Playwright** (`scripts/record_demo.mjs`) showing working software with seeded realistic data (never a landing-page tour), with an optional 1-line `ffmpeg` command to layer your raw voiceover.

### 5. Human-in-the-Loop Form Fill - `form-fill`

Requires Playwright MCP. Opens `apply.ycombinator.com`, checks live selectors, fills every section from your locked profile, shows a screenshot for approval, and leaves all Save/Submit clicks to you.

---

## Full flow

```
"Help me apply to YC with my repo + website"
        │
        ▼
  auto-ingest
  ├── scan_repo.py (stack, AI tools, git velocity, contributors, voice)
  ├── website crawl (product, pricing, links) + 4-6 competitors
  └── optional connectors (Stripe/bank CSV, LinkedIn PDF, prior YC app)
        │
        ▼
  founder-profile (Fast-Track: 5-8 human-only questions)
  ├── Reapply check (scenarios A-E)
  ├── Origin story, impressive thing, wildcard hack, equity
  └── Angle analysis -> confirm before drafting
        │
        ▼
  yc-application
  ├── Gatekeeping questions first (50-char pitch, product, impressive thing)
  ├── Complete remaining sections in founder's real voice
  └── Partner critique + Anti-AI-Slop pass -> fix all [KILL] flags
        │
        ▼
  video-demo
  ├── 60s unscripted founder shot card + ffmpeg audit_video.py
  └── Playwright record_demo.mjs -> working product demo .mp4
        │
        ▼
  form-fill (+ Playwright, optional)
  ├── Open apply.ycombinator.com (you log in)
  ├── Batch-fill each section -> you approve screenshot
  └── You click Submit
```

---

## Without the form filler

Playwright form fill is completely optional. Run `auto-ingest` + `founder-profile` + `yc-application` + `video-demo` to get partner-reviewed answers in `.temp/yc-application-draft.md` and a ready-to-upload demo video, then paste them yourself.

---

## Maintenance

**Every batch (4x/year):** refresh `yc-context.md` (open batch, calendar, RFS list, deal terms) and its `last-verified` date. It is the only file with batch names and deadlines. Run `python3 scripts/check_facts.py --strict` locally.

**Every year:** re-verify deal terms, partner roster, acceptance rate stats.

See `docs/sources.md` for all citation URLs.

---

## Structure

```
AGENTS.md                       portable entrypoint (Codex, Cursor, Antigravity, Copilot)
CLAUDE.md                       Claude Code entrypoint & conventions
.agents/skills.json             Antigravity / Agent Skills workspace manifest
.antigravity-plugin/plugin.json Antigravity native plugin manifest
.cursor/rules/apply-yc.mdc      Cursor project rule
.github/copilot-instructions.md GitHub Copilot repository instructions
skills/
  onboarding/
    SKILL.md                    entry point - routes to zero-load or targeted mode
  auto-ingest/
    SKILL.md                    zero-load repo + website + connector intake
    scripts/scan_repo.py        git velocity, stack, AI tools, contributors, voice
    scripts/parse_connectors.py Stripe/bank CSV, prior app parser, secret redactor
  founder-profile/
    SKILL.md                    Fast-Track & full discovery + angle analysis
  yc-application/
    SKILL.md                    router + 9 workflow modes + core principles
    references/
      application-questions.md  full question list, rubrics, real examples
      critique-rubric.md        partner checklist + Anti-AI-Slop + retention/wrapper checks
      rejected-patterns.md      rejection postmortems, before/after diffs, partner tips
      successful-applications.md 8+ annotated accepted applications
      interview-prep.md         10-min format, 1-shot stress test, post-submit updates
      reapplying.md             "what changed" strategy (scenarios A-E)
      video-and-demo.md         founder video & demo guidelines
      yc-context.md             calendar (single source), deal terms, Paxel, RFS, partners
      garry-philosophy.md       Garry Tan operating principles
  video-demo/
    SKILL.md                    60s shot card, local video auditor, auto-demo recorder
    scripts/audit_video.py      ffmpeg/ffprobe + transcript YC video checker
    scripts/record_demo.mjs     Playwright working-product demo recorder
  form-fill/
    SKILL.md                    Playwright human-in-the-loop form filler
    references/field-map.md     form selectors
    scripts/dump-form-fields.js re-check live selectors (reads no values)
scripts/
  install.sh                    universal installer (Claude, Cursor, Codex, Antigravity, Copilot)
  check_facts.py                5-file version sync + stale-fact check
evals/
  evals.json                    15 test cases across all 6 skills
  validate_evals.py             CI coverage validator
  inputs/                       real accepted applications (Flex S16, OpenPhone S18, Muse W12)
docs/
  sources.md                    all citation URLs + refresh schedule
```

## License

MIT

---
> README maintained automatically by [🐘 elephant](https://github.com/tonone-ai/elephant) - keep your docs in sync without the manual work.
