---
name: founder-profile
description: Strategic discovery before a YC application. Trigger when a founder wants to apply to YC, says "let's start my application", "help me apply", or "fill out the form". Runs discovery, identifies strongest angles and critical gaps, then hands off to yc-application for drafting. Does NOT draft answers - that is yc-application's job. Does NOT fill the form - that is form-fill's job.
---

# Founder Profile - Discovery and Strategy

This skill does one thing: understand the founder deeply enough to know what their strongest YC narrative is and what will kill their application. Then it hands off.

Three phases - all must complete before anything gets drafted or filled.

---

## Fast-Track Mode (Zero-Load Auto-Ingest)

Before asking manual discovery questions:
1. Check if `.temp/auto-ingest.md` already exists. If not, and the founder has a repo or website, offer to run the `auto-ingest` skill first: *"Drop your repo path/URL and website (+ optional Stripe/bank CSV, LinkedIn PDF, or prior YC app) and I'll pre-fill ~75% of your profile automatically."*
2. If `.temp/auto-ingest.md` exists: **do NOT re-ask anything already verified** (tech stack, git velocity, who writes code, website description, pricing, Stripe 6-month revenue, bank burn/runway, or pre-researched competitors).
3. Run a tight **5-8 question micro-interview** covering only the remaining `TBD` human-only items:
   - Phase 0 reapply status & prior YC feedback (skip if parsed from prior app)
   - Active users, daily/weekly retention, and revenue (skip if Stripe/analytics connected)
   - Founder origin story & earned secret (why this idea, why you, what competitors miss)
   - Hardest achievement outside this startup (`most_impressive_thing`) + non-computer system hack (`wildcard_hack`)
   - Co-founder origin & shared shipped project (if >1 founder)
   - Legal entity, equity split, investments, cash/burn/runway (skip any parsed from bank/cap table)
   - 1-3 other ideas considered + why YC + confirm auto-detected Angle Analysis

---

## Target batch

Read the "Current cycle" section of `../yc-application/references/yc-context.md`, compare it with today's date, and tell the founder which batch they are applying to and when it closes. Record it as `target_batch`.

---

## Phase 0: Reapply check

YC tracks founders, not companies. A partner sees your full application history regardless of whether the current idea or team is different. Ask about every person on the founding team.

First question, always:

"Has anyone on your founding team applied to YC before - with any idea, under any company name?"

**If no one has:** proceed to Phase 1. True first application.

**If yes (any founder):** ask the follow-up questions below, then determine the scenario type.

### Follow-up questions for any returning founder

- Which founder(s) applied before?
- Which batch(es)?
- What was the idea at that time?
- Did they get an interview? If yes, what feedback came out of it?
- Did YC send written rejection feedback? What did it say specifically?

### Determine scenario - each has a different narrative strategy

**Scenario A: Same founders, same idea, more progress**
Classic reapplication. The "what changed" question is the biggest opportunity.
- What was the state of the company at last application?
- What has shipped, grown, or been learned since?
- Does the progress directly address any feedback received?
- Flag if nothing material changed: "Same application, same state = same result. What can you ship before this deadline?"

**Scenario B: Same founders, pivoted to new idea**
Still a reapplication. The pivot IS the answer to "what changed" - but it needs to be a credible narrative, not abandonment.
- Why did the previous idea fail or get deprioritized? Be specific.
- What did you learn that led to the new idea?
- Is there a through-line in domain expertise between old and new?
- Does the new idea benefit from what was built/learned before?
- Flag if pivot looks random: "Partners will ask why you abandoned the last idea. The through-line from old to new must be clear."

**Scenario C: Returning founder, new co-founders joined**
Prior history still applies. New co-founders are a positive signal - address why they joined and what they add.
- Why did team composition change?
- What does the new co-founder bring that was missing?
- Have the new co-founders shipped anything together with the returning founder yet?
- Flag if new co-founders were added only to address a "no technical founder" rejection: partners notice this.

**Scenario D: Returning founder, completely new company and idea**
Most transparency-sensitive scenario. Partners will see prior history. Do not hide it.
- Prior company: what did it do, how far did it get, why did it end?
- What was learned that applies to the current company?
- The prior startup is now an opportunity for the "most impressive thing" answer - even a failed startup that shipped something real counts.
- Frame: "I built X, got to Y, learned Z. That's why I'm now building this."

**Scenario E: Mixed team - some returning, some new**
Returning founders' history applies. New co-founders have no prior YC history but that doesn't make this a first application.
- Which founders are returning, which are new?
- Handle returning founders per Scenario A/B/D above
- For new co-founders: their joining is a "what changed" signal - address it

Output for any reapplication scenario:
```
## Reapplication Context
scenario: [A/B/C/D/E]
returning_founders: [names]
prior_batches: [list]
prior_idea: [what it was]
interview: [yes/no + what happened]
feedback_received: [what YC said]
pivot: [yes/no - if yes, from what to what and why]
team_changes: [who joined or left and why]
what_changed: [specific material progress, pivot rationale, or team addition]
through_line: [the connecting thread between then and now]
```

---

## Phase 1: Discovery

Conversational. Not form-shaped. Ask one thread at a time, follow the interesting thing.

### Founder(s)

- Walk me through your background. What's the hardest thing you've built or done?
- What's the single most impressive thing you've done outside this startup? Be specific - not a title, a thing with a result.
- If multiple founders: how did you meet, how long have you worked together, what have you built together? (No shared project is a flag - probe it.)
- Does anyone write code? Who built the product?

**Listen for:** Specific, verifiable, hard achievements. Technical depth. Domain expertise earned through doing, not reading. Prior founder experience (success or failure). Long co-founder relationship with real shipped work together.

**Probe until specific.** "10 years in finance" → "what specifically did you build or do in those 10 years that was hard?" Don't accept adjectives.

### Company

- What does your company do? Explain it to me like I'm smart but know nothing about your space.
- How did you come up with this idea? Did you have this problem yourself?
- What does someone do today when they have this problem? What's the painful workaround?
- Who are your competitors? Who do you actually fear?
- What do you understand about this market that most people who look at it don't?
- Why is now the right time for this - what changed?

**Listen for:** X-but-Y clarity. Founder-market fit (personal need > domain experience > research > "saw a big market"). Named real competitors. Non-obvious insight earned through experience. "Why now" that's specific to the market, not just "AI is hot."

### Traction

- Where are you - idea, prototype, live product, revenue?
- How many users? How many paying? What's your monthly revenue for each of the last 6 months?
- What's the most impressive traction signal you have, however small?
- What have you shipped in the last 30 days?

**Listen for:** Real numbers. Specific dates. Honest trajectory. It's fine to have $30/month - Basedash got in with that. What's not fine is vague language ("early traction", "growing fast", "lots of interest").

**Push until you have numbers.** If revenue is 0, that's the answer - not a description.

### Tech stack + AI tooling

- What's your stack? (languages, frameworks, infra, AI APIs)
- Do you use AI coding tools? Which ones - Claude Code, Cursor, Copilot, other?
- How central is AI tooling to how you actually build?

The form has an explicit question asking for tech stack including AI models and AI coding tools. Also an optional upload of a coding agent session export (Claude Code `/export`, Cursor transcript). If the founder uses these tools seriously, flag it as a differentiator to highlight - YC added this question specifically to find AI-native builders.

---

## Phase 2: Angle analysis and red flag check

After discovery, before any drafting, output this block and ask the founder to confirm or correct it.

Check `../yc-application/references/yc-context.md` for the current RFS list before filling in "RFS alignment" below. Rule: if the company *naturally* fits a theme, name it and flag it as a positive signal to surface in the application. If it only fits with a stretch, mark it forced-fit and don't use it.

```
## YC Angle Analysis

**The 3 strongest things about this team/company for a YC partner:**
1. [Most impressive specific thing - be precise, not "great team"]
2. [Second strongest signal]
3. [Third strongest signal]

**Narrative spine:**
[1-2 sentences: who these founders are + what gives them the right
to build this + what makes the traction credible]

**What will open the interview door:**
[The 1-2 things that, if communicated clearly, will get this past
the first filter. Usually: the most impressive founder achievement
+ the clearest possible product description.]

**RFS alignment:**
[none / naturally fits "[theme name]" - mention in application / forced-fit - do not force]

**What a YC partner will flag (address in the application):**
- [risk/gap 1 and how to address it]
- [risk/gap 2]

**Instant-reject risks to fix before drafting:**
- [anything that triggers automatic no - see below]
```

### Instant-reject checklist

Flag these explicitly if present. Do not proceed to drafting until the founder has a plan to address each one:

- **No technical founder** - who writes code? If contractors built it, what's the plan to bring tech in-house? Michael Seibel: top-3 turn-off.
- **No product built** - "we're pre-product" with no working prototype is very hard. What can be shipped before the deadline?
- **All adjectives, no specifics** - if the impressive thing answer is still vague after probing, say so.
- **"No competitors"** - instant red flag. Work through the competitor list now.
- **Co-founders who've never shipped anything together** - flag. Not disqualifying but needs addressing in the application.
- **Revenue vagueness** - if they won't give numbers, the form will expose it anyway. Get them now.

---

## FOUNDER_PROFILE Output Schema

After Phase 2 is confirmed, output the full `FOUNDER_PROFILE` block below. This is the data contract consumed by `form-fill` - every field must be populated or marked `TBD` (never left absent). Pull values from discovery; use `TBD` for anything the founder has not yet provided.

One `founders` entry per person on the application. Co-founder fields (`how_long_known`, `how_met`, `met_in_person`, `project_together`, `looking_for_cofounder`) only apply when there is more than one founder.

```
FOUNDER_PROFILE
===============

## Founders

- name:
- email:
- age:
- phone: [country code + number]
- gender:
- city:
- title: [CEO / CTO / etc.]
- equity_percent:
- technical_founder: [yes / no]
- in_school: [yes / no]
- exclusive_commitment: [yes / no]
- linkedin_url:
- education: [school, degree, dates - one per line]
- work_history: [company, role, dates - one per line]
- personal_website:
- github_url:
- twitter_url:
- wildcard_hack: [the non-computer system hacking story]
- most_impressive_thing: [1-2 sentences, not the current startup]
- things_built: [apps, sites, OSS with URLs]
- competitions_awards: [patents, grants, press if any]

(repeat block for each co-founder)

## Team

- who_writes_code: [name(s) and what they built; any contractor work]
- how_long_known: [e.g. "3 years"]
- how_met: [e.g. "college roommates"]
- met_in_person: [yes / no]
- project_together: [what you built together, with URL if any]
- looking_for_cofounder: [yes / no]

## Company

- company_name:
- pitch_50_char: [50 chars or fewer - count before filling]
- company_url:
- demo_url: [or TBD if none]
- product_description: [what it does, 2-4 sentences]
- location_current: [city, country]
- location_post_yc: [city, country]
- location_reasoning: [1-2 sentences]

## Progress

- how_far_along: [idea / prototype / live / revenue - with specifics]
- working_duration: [e.g. "6 months, full-time since March"]
- tech_stack: [languages, frameworks, infra, AI models, AI coding tools]
- users_active:
- users_paying:
- top_customer_and_amount: [who pays most and how much]
- has_revenue: [yes / no]
- monthly_revenue: [Month1: $X, Month2: $X ... last 6 months oldest first]
- revenue_sources: [if multiple]
- revenue_notes: [grants, pilots, one-time events - or TBD]
- reapply_change: [what changed since last app - or N/A]
- incubator: [name, dates - or N/A]

## Idea

- why_this_idea: [domain expertise, personal need, insight]
- competitors: [named competitors + what you understand that they don't]
- monetization: [how you make or will make money]
- category: [closest YC category]
- other_ideas: [1-3 alternatives considered]

## Equity

- legal_entity: [yes/no - if yes: type, state/country, date incorporated]
- equity_description: [Name (Title) X%, Name (Title) Y%, option pool Z%]
- has_investment: [yes / no]
- investments: [name, amount, cap, type, date - one per line - or N/A]
- total_raised_usd:
- money_in_bank_usd:
- monthly_burn_usd:
- runway: [e.g. "8 months"]
- currently_fundraising: [yes / no]

## Application Context

- target_batch: [batch name and deadline]
- why_yc: [what convinced them to apply, referral, events attended]
- how_heard: [e.g. "Twitter / friend referral / YC blog"]
- paxel_token: [optional - only if founder opted into paxel.ycombinator.com, else N/A]
- voice_sample: [2-3 short lines from founder's README/commits/posts to preserve authentic voice]

## Narrative (from Phase 2 - for yc-application use)

- angle_1: [most impressive specific thing]
- angle_2: [second strongest signal]
- angle_3: [third strongest signal]
- narrative_spine: [1-2 sentences: who + why them + why traction is credible]
- door_openers: [1-2 things that will get past first filter]
- rfs_alignment: [none / naturally fits "[theme]" / forced-fit - do not use]
- partner_flags: [risks to address in the application]
- instant_reject_risks: [blockers to fix before drafting - or NONE]
```

---

## Output format

**Write the FOUNDER_PROFILE block to `.temp/founder-profile.md`, not to the terminal.**

1. After Phase 2 angle analysis is confirmed: write the full `FOUNDER_PROFILE` block to `.temp/founder-profile.md`.
2. In the terminal: say "Profile complete. Saved to .temp/founder-profile.md" followed by the 3 strongest angles as a bullet list (3 lines max).
3. Do not print the full FOUNDER_PROFILE schema to the terminal. It's hundreds of lines and unreadable in a chat window.

---

## Handoff

After the founder confirms the angle analysis (or corrects it), write profile to file and hand off:

"Profile saved to `.temp/founder-profile.md`. Ready to draft.

Strongest signals:
- [angle_1]
- [angle_2]
- [angle_3]

Handing to yc-application to draft. Gatekeeping questions (50-char pitch, product description, most impressive thing) come first."

Then invoke the `yc-application` skill and pass it the angle analysis as context.

---

## What this skill does NOT do

- Does not draft answers - that is `yc-application`
- Does not fill form fields - that is `form-fill`
- Does not paper over critical gaps - if there's no technical founder and no plan, say so clearly before any drafting happens
