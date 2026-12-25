# YC Context

Strategic context for founders deciding whether to apply, what YC is currently looking for, and the deal terms.

**This file is the only place batch names and deadlines are written.** Every other skill file points here. `scripts/check_facts.py` enforces that.

## Current cycle

<!-- last-verified: 2026-12-25 -->

**Open batch: Spring 2027.** Runs March to June 2027 in San Francisco. On-time applicants get a decision by March 12, 2027. Interviews are mostly by video in February and March, and the decision usually arrives by email within 24 hours of the interview. Late applications are considered, with no promised reply date. YC reviews on a rolling basis and often interviews early, so earlier is better.

### Application calendar

| Batch | On-time deadline (8pm PT) |
|---|---|
| Spring 2027 | 2027-02-22 |
| Summer 2027 | 2027-04-26 |
| Fall 2027 | 2027-07-26 |
| Winter 2028 | 2027-11-08 |

**How to use the calendar:** compare today's date with the table. The target batch is the first row whose deadline has not passed. If that is not the open batch named above, the rest of this section is out of date: confirm at ycombinator.com/apply. If every row has passed, do not guess a date. Fetch ycombinator.com/apply or ask the founder to check it.

## Batch structure

Four batches a year: Winter (January to March), Spring (March to June), Summer (July to September), Fall (October to December). Accepted companies are invested in as soon as they are accepted, not at batch start.

**Early Decision** lets you apply now for a future batch (e.g. apply in July for the Winter batch). Useful if you're a current student graduating later, or you want to get on YC's radar without committing to drop everything next month.

**Inside the batch:** YC has described small groups of companies that meet weekly with a dedicated General Partner, plus group dinners and an in-person kickoff (noted July 2026). The FAQ puts the program's time commitment at a few hours per week. Founders are expected to work on the company full time.

## Deal terms (current standard)

YC invests **$500,000** in two SAFEs (source: ycombinator.com/deal):
- **$125k post-money SAFE for a fixed 7%** of the company, including any existing option pool
- **$375k uncapped MFN SAFE.** It converts on the best terms later SAFE investors get (Most Favored Nation). YC's example: at a $15M post-money cap it becomes 2.5%

YC also gets pro rata and participation rights in later rounds. No program fees. The terms are the same for every company. YC invests in US, Canada, Cayman and Singapore corporations.

## Acceptance dynamics

YC publishes no acceptance rate. The volume and rate figures below are third-party estimates; say so if you quote them.

- Roughly 30,000 applications per batch, ~250-300 accepted → **~1-2%**
- ~3-5% of applicants get an interview; of those, ~25-40% get offers

From YC's FAQ:
- About 40% of each batch is "just an idea" at acceptance
- 7% of recent batches had over $50k monthly revenue
- About half of a typical batch applied more than once before getting in
- Solo founders are regularly accepted

**What this means strategically:**
- The application is a clarity test more than an idea test
- Getting to an interview is the hard part
- A rejection is not final; progress between applications is what counts

## What YC is looking for

The five points below are commentary from 2025 and early 2026. Treat them as background, not current policy. The RFS list further down is the fresher signal.

Garry Tan (CEO) and the partners have described these priorities:

**1. AI-native companies, not AI-bolted-on.** Spring 2025 batch was 70+ AI companies in 18 categories. Garry: "YC wants founders who treat AI agents not as features but as the core operating system of brand-new companies and industries." Companies are growing 10-20% per week (vs. the historical 2-4%) because AI has shifted software from "nice to have" to "I need it now."

**2. Vertical AI agents, plus the physical world.** Agents that replace a human workflow, not tools layered on top. The current RFS list also leans toward robotics, space, data-center supply and government. Don't assume "AI wrapper on SaaS" is the median expectation; bring a real domain angle, software or physical.

**3. Small teams reaching big revenue.** YC companies with 10-20 people reaching $10-20M ARR in 10-20 months. The current YC is comfortable funding companies that explicitly plan to stay lean.

**4. Founders who shipped before they applied.** "About a quarter of the current YC batch is vibe coding their way to product market fit." The bar to ship has collapsed; the bar to demonstrate execution has risen.

**5. AI coding tool fluency & Paxel.** The application has asked for your tech stack *including AI models and AI coding tools*, and has experimented with an optional coding agent session upload (not seen on the form on 2026-12-25; confirm on the live form). YC also offers an optional, opt-in **Paxel builder report** (`paxel.ycombinator.com`): a local Docker analyzer (`curl -fsSL https://paxel.ycombinator.com/upload.sh | bash`) that scans local Claude Code, Cursor, and Codex CLI session transcripts without uploading raw source code or `.env` files. It generates a Builder Profile scoring steering, execution, engineering quality, product instinct, and planning (archetypes such as The Architect, Velocity Machine, Quality Guardian) and produces a Paxel token/ID that founders can optionally attach to YC applications. Always let the founder review `paxel.ycombinator.com` and decide whether to opt in - never run it without explicit permission.

## YC's AI-native company doctrine

YC has published specific doctrine on what "AI-native" means operationally. These concepts come up in interviews and are strong signals in applications. Founders building AI-native companies should be able to speak to these fluently.

**AI as operating system, not tool.** AI should not be a tool your company uses - it should be the OS your company runs on. Every workflow, decision, and process flows through an intelligent layer. The right person with AI tools can now build features that used to require an entire team.

**Closed loops everywhere.** Old companies ran as open loops: make a decision, execute it, don't systematically measure the outcome. A closed loop is self-regulating: it continuously monitors output and adjusts to better meet the stated goal. Every important process should be captured by an intelligent closed loop that captures information, feeds it back, and improves over time.

**Make your company queryable.** The whole organization should be legible to AI. Every important action should produce an artifact that the intelligence at the center of the company can learn from. Record meetings with AI notetakers, minimize DMs and emails, embed agents in communications, build custom dashboards for everything (revenue, sales, engineering, hiring, ops). Provide models with as much context as you would provide an employee.

**Software factories.** The next evolution of test-driven development. Humans write a spec and a set of tests that define success, then AI agents generate the implementation and iterate until the tests pass. The human defines what to build and judges the output; actual code is the agent's job. Some companies already have repos that contain no handwritten code, just specs and test harnesses.

**No more human middleware.** The classic management hierarchy no longer makes sense. If your company is queryable, artifact-rich, and legible to AI, you should have almost no human middleware. Your company's velocity is only as fast as its information flow - every layer of human routing you remove is a direct speed gain.

**Token-max, not headcount-max.** Maximizing token usage, not headcount, is the critical shift. The best companies will be the ones that are token-maxing. Be willing to run an uncomfortably high API bill because it's replacing what would have taken a far more expensive and inflated headcount. Dramatically leaner engineering, design, HR, and admin teams.

**The early-stage advantage.** Startups don't have legacy systems, org charts, or thousands of people to retrain. Existing companies have to maintain a live product while unwinding years of standard operating procedures. Startups can design their systems, workflows, and culture around AI from the start, and can operate a thousand times faster than the incumbents. You cannot outsource your conviction on the power of these tools - you need to develop it yourself by actually sitting with coding agents and using them.

**Three employee archetypes (per Jack Dorsey, widely cited at YC):**
- *IC / builder-operator:* directly makes and runs things. Not limited to engineers. Everyone builds. Everyone comes to meetings with working prototypes, not pitch decks.
- *DRI (directly responsible individual):* focused on strategy and customer outcomes. Not a classic manager. One person, one outcome, no hiding.
- *AI founder:* still builds, still coaches, leads by example. If you're the founder, this needs to be you at the forefront - not delegating your AI strategy to someone else.

**How to use this in the application:** These concepts belong in answers about *why you'll win* (D1, D3) and *how you operate* (B section, team, co-founder story). Don't name-drop "token-max" as a buzzword - demonstrate it with specifics: your team size, your API bill, what you've shipped without a full engineering team.

## Requests for Startups (from ycombinator.com/rfs)

Latest published list as of 2026-12-25 is **Winter 2027**, even though the open batch is Spring 2027. Lists rotate almost completely each time, so re-check the page.

- **Startups in a World of Abundant Space Access** (Ankit Gupta) - businesses that assume launch costs fall 100x
- **The $15-an-Hour Expert** (Brad Flora) - AI that lets ordinary workers do work where a credential is the bottleneck
- **Robots Made in America** (Diana Hu) - US robot hardware and supply chains, including magnets and motors
- **LLMs That Write Well** (Jared Friedman) - a model people like talking to
- **Plaid for Government Benefits** (Gustaf Alströmer) - verified income, tax and residency data for benefit programs
- **Wall Street for the Physical Buildout** (Brad Flora) - lending, leasing and hedging for robots and GPU capacity
- **Vertical Foundation Models** (Diana Hu) - specialized models for manufacturing, energy and biology
- **AI for City Hall** (Gustaf Alströmer) - permits, 311, public records, licensing, inspections
- **Data Center Supply Chain** (Jared Friedman) - transformers, switchgear, cooling and more
- **AI for the Air-Gapped Economy** (Brad Flora) - frontier AI on-prem for defense, banks, hospitals
- **Own Your Intelligence** (Jon Xu) - companies owning and improving specialized models instead of renting

**How to use the RFS:** Don't reverse-engineer your company to match an RFS. If your company *naturally* fits one, mention it. Most funded companies fit none.

## YC partners (you'll likely interview with one of these)

From ycombinator.com/people, 2026-12-25. This roster changes - don't treat names here as permanent.

- **Garry Tan** - President & CEO. Co-founded Posterous (acquired by Twitter), Initialized Capital. Strong interest in AI, contrarian bets, San Francisco. Not listed among the interview-rotation Managing/General Partners below - his current role is company-wide leadership, not routine partner interviews.

**Managing Partners:**
- **Jared Friedman** - Co-founder of Scribd (YC S06). Long YC tenure.
- **Diana Hu** - Co-founder/CTO of Escher Reality (YC S17, acquired by Niantic). AR/AI background.
- **Harj Taggar** - Founder of Triplebyte (YC S15) and Auctomatic (YC W07). Lightcone podcast host.

**General Partners:**
- **Gustaf Alströmer** - Ex-Airbnb Growth lead; ex-CEO of Heysan (YC W07). Industrial/hard-tech interest.
- **Harshita Arora** - Co-founded AtoB (YC S20), trucking fintech infra.
- **Grey Baker** - Co-founder of Pincites (S23) and Dependabot; early GoCardless (YC S11).
- **Tom Blomfield** - Co-founder of Monzo and GoCardless (YC S11).
- **Tyler Bosmeny** - Co-founder/CEO of Clever (S12).
- **Raphael Schaad** - General Partner.
- **Vivian Midha Shen** - General Partner.
- **Nicolas Dessaigne** - Co-founder of Algolia (YC W14).
- **Aaron Epstein** - Co-founder of Creative Market (YC W10, sold to Autodesk).
- **Brad Flora** - Co-founder of Perfect Audience.
- **Chris Golda** - Co-founder of BackType (YC S08, acquired by Twitter); Apache Storm.
- **Ankit Gupta** - Co-founder of Reverie Labs (acquired by Ginkgo Bioworks, 2024).
- **Pete Koomen** - Co-founder of Optimizely (W10).
- **David Lieb** - Co-founder of Bump (S09, acquired by Google).
- **Andrew Miklas** - Co-founder of PagerDuty (YC S10, NYSE:PD).
- **Jon Xu** - Co-founder of FutureAdvisor (YC S10, acquired by BlackRock).

**No longer on the active partner roster (as of this refresh) - keep for historical/citation context only, not as "who might interview you":**
- **Dalton Caldwell** - Partner Emeritus. Recorded the still-canonical Interview Guide video. Was Head of Admissions for years.
- **Michael Seibel** - Left YC in March 2025. Co-founded Twitch. Led the accelerator 2016-2024. His blog posts, podcast clips, and recorded talks are still canonical advice.
- **Jessica Livingston** - Now listed as "Founder, Retired." Author of "Founders at Work." Advice still circulates.
- **Eric Migicovsky** and **Anu Hariharan** - wrote RFS themes in earlier batches, no longer appear on the current partner roster.

You don't pick which partner reviews you. All partners read all applications independently to avoid groupthink.

## Should this founder apply at all?

Some calibration questions a founder might ask:

**"Am I too early?"** No. About 40% of each batch is "just an idea" (YC FAQ). If you have a co-founder team and an idea you're excited about, apply. Waiting for traction usually means waiting too long.

**"Am I too late / too far along?"** Probably not. 7% of recent batches had over $50k monthly revenue at acceptance. Companies like Rappi and MessageBird joined YC at $1M+ ARR. Stage isn't disqualifying.

**"I'm a solo founder. Should I apply?"** Yes, with eyes open. YC regularly accepts them, though going alone is harder (Basedash's Max Musing got in solo). Address it directly in the application - explain why solo and what your hiring/co-founder plan is.

**"I'm not in the US. Should I apply?"** Yes. YC funds globally, and you do not need a US company or visa before applying. The constraint is being in San Francisco for the batch.

**"I don't have a technical co-founder. Should I apply?"** With caution. Michael Seibel: "The founding team can't build an MVP and relies on external contractors" is one of YC's top three turn-offs. If you're a non-technical founder, either find a technical co-founder before applying, or address the gap directly with strong evidence you can ship without one.

**"My idea is in a 'boring' or non-AI space. Should I apply?"** Yes. YC still funds non-AI companies. The current batch is AI-heavy because that's where founders are concentrated, not because YC has narrowed its interest. Industrial, fintech, healthcare, and consumer plays still get in regularly. Mention "why now" specifically - what changed in your space that makes this the right moment.

## What YC will not do

- Pay attention to credentials in lieu of progress. Stanford and MIT founders get rejected all the time. Self-taught founders from outside the US get accepted.
- Negotiate the deal. Same two SAFEs for everyone.
- Run the program remotely. They tried during Covid and explicitly went back to in-person in 2022. You will move to SF for 3 months.
- Sign NDAs to read your application. Don't ask.

## Useful URLs

- Application: ycombinator.com/apply
- Application essay (Paul Graham): ycombinator.com/howtoapply
- Interview Guide: ycombinator.com/interviews
- FAQ: ycombinator.com/faq
- Requests for Startups: ycombinator.com/rfs
- Successful application example (Dropbox): ycombinator.com/apply/dropbox
- Video guidelines: ycombinator.com/video
