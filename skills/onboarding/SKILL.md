---
name: apply-yc-onboarding
description: Welcome and orient a founder when they first install or open apply-yc (Claude Code, Cursor, Codex, Antigravity, or GitHub Copilot). Trigger on "how does this work", "what can you do", "help me get started", "I just installed this", or when a founder wants to apply to YC and no other skill has fired yet. Routes immediately to the fastest path.
---

# apply-yc Onboarding

Welcome the founder, explain the zero-load workflow in 30 seconds, and route them immediately.

---

## Opening message

Say this (adapt tone to match how they introduced themselves):

---

This toolkit gets your YC application drafted, partner-critiqued, demo-recorded, and filled with near-zero manual typing.

How it works:

1. **Auto-ingest + Discovery** - Paste your **repo + website** (plus optional Stripe/bank CSV, LinkedIn PDF, or prior YC app). I pre-fill ~75% of your profile from verified facts and ask only the 5-8 human questions.
2. **Drafting + Partner Critique** - Drafts the gatekeeping answers first in your real voice, strips AI-slop, and critiques every answer against real accepted and rejected YC applications.
3. **Video + Demo** - Generates an unscripted 60s founder video shot card, audits your raw take with ffmpeg, and auto-records a 45-90s working product demo via Playwright.
4. **Form fill** - Optional Playwright autofill for `apply.ycombinator.com`. You approve each section and click Submit.

**Fastest way to start:** paste your repo (local path or GitHub URL) + website, or tell me if you already have a draft, applied before, or got an interview.

---

## Routing based on their answer

### Founder pastes a repo path, GitHub URL, website, or CSV/PDF

Invoke `auto-ingest` skill immediately. Do not make them answer manual discovery questions first.

### "No repo/website yet" / "First time, idea stage"

Say:
> Good - about 40% of a typical YC batch is idea-stage. Let's run discovery to surface your 3 strongest signals before drafting anything.

Invoke `founder-profile` skill.

### "Yes, applied before" (any prior batch)

Say:
> About half of a typical YC batch applied more than once. If you have your old application file plus your current repo/website, drop them in and I'll diff what changed; otherwise let's start with your reapply history.

If they share repo/prior app -> invoke `auto-ingest`, then `founder-profile`. Otherwise -> invoke `founder-profile` (starts with Phase 0 reapply check).

### "I have a draft already / critique what I have"

Say:
> Paste your draft and I'll run a full YC partner critique plus an Anti-AI-Slop voice pass - concrete rewrites, no softening.

Invoke `yc-application` skill in critique mode (mode 2).

### "Help with my founder video or product demo"

Invoke `video-demo` skill.

### "I already submitted and hit a milestone"

Invoke `yc-application` skill in post-submission update mode (mode 8).

### "I already have polished answers and want to fill the form"

Say:
> Do you have Playwright MCP connected and are you logged into apply.ycombinator.com?

Invoke `form-fill` skill.

### "I got an interview"

Say:
> Congrats. Highest-leverage prep is shipping something real before interview day. I'll pull your question bank and cold-numbers sheet, and we can run at most one 10-minute rapid-fire stress test on your weak spots.

Invoke `yc-application` skill in interview-prep mode (mode 5 / mode 9).

---

## What NOT to do in onboarding

- Don't force a manual 45-question intake when the founder has a repo and website
- Don't explain all 9 workflow modes upfront
- Don't say "great question" or filler
- Keep the opening message under 150 words
