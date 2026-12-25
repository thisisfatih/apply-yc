---
name: video-demo
description: Prepare, audit, and record YC application videos. Trigger when a founder asks for help with the 1-minute founder video, wants to AI-generate a video, wants their recorded take reviewed, or wants to auto-record a 3-minute product demo with Playwright. Generates unscripted 60s shot cards, audits raw founder takes with ffmpeg, and auto-captures working product demos.
---

# Video Coach, Auditor & Auto-Demo Recorder

YC requires two completely different videos with opposite rules on automation:

1. **1-Minute Founder Video** - **NEVER AI-generate this.** No AI avatars, no synthetic TTS voiceovers, no word-for-word scripts, no background music. YC uses this video to judge human clarity, energy, and co-founder chemistry.
2. **Product Demo Video (up to 3 min)** - **CAN be auto-recorded via Playwright.** Shows working software with real data (never a landing-page tour or empty state).

If a founder asks to AI-generate the founder video, explain this rule in 2 lines and immediately pivot to Mode 1 (Shot Card) + Mode 2 (Video Audit) for the founder video, and Mode 3 (Auto-Demo) for the product demo.

---

## Mode 1: 60-Second Founder Video Shot Card (Unscripted)

Read `.temp/founder-profile.md` or `.temp/yc-application-draft.md` and write a 4-bullet cue card to `.temp/founder-video-card.md` (NEVER a script to read verbatim):

- **0:00-0:10 (Intro):** Name, role, company. Every equity-holding co-founder speaks.
- **0:10-0:30 (What you make):** Plain-English expansion of the 50-char pitch. Zero buzzwords.
- **0:30-0:45 (Why you):** One hard verifiable fact per founder (not adjectives).
- **0:45-0:60 (Traction & velocity):** Current users/revenue or what shipped in the last 30 days.

Include the 5-point setup checklist:
- Quiet room, no echo, no AC hum
- Decent mic (AirPods or USB mic beats laptop mic)
- Window/light in front of you (not behind)
- Camera at eye level (stack books under laptop)
- All co-founders on camera (record a video call if remote)

Tell the founder: *"Do 3 unscripted takes looking at the lens, pick the most natural one, and drop the file path here so I can audit it."*

---

## Mode 2: Local Founder Video Auditor

Once the founder records a raw take (`.mp4`, `.mov`, `.webm`), run:

```bash
python3 skills/video-demo/scripts/audit_video.py <path-to-video> --transcript <optional-transcript.txt>
```

What the auditor checks:
- **Hard YC limits:** duration `<= 60.0s` (flags over-limit as `[FAIL]`, `> 58s` or `< 35s` as `[WARN]`), file size `<= 100MB`
- **Video framing:** resolution, landscape vs portrait, codec readability
- **Audio quality (via `ffmpeg`):** confirms audio stream exists, checks mean loudness (flags quiet/muffled `< -30 dBFS`), peak clipping (`>= -0.5 dBFS`), and long silences
- **Transcript & tone (when provided):** speaking pace in WPM (target 130-175 WPM), banned buzzwords/AI-speak, filler density

Present ONLY a compact pass/fail scorecard plus **at most 3 blunt fixes** (e.g. "Cut 7 seconds from the intro", "Move closer to the mic - mean audio is -36 dB", "Drop 'AI-powered ecosystem'"). Never ask them to overproduce or add music/edits.

---

## Mode 3: Playwright Auto-Demo Recorder (Working Product)

Automates recording a crisp **45-90 second** product demo showing the "magic moment" with real data.

### Step 1: Design the flow manifest (`.temp/demo-flow.json`)

From the founder's repo and live product URL, design a 5-10 step flow that:
- Skips the marketing homepage / hero section completely
- Logs in using env vars (`${DEMO_EMAIL}`, `${DEMO_PASSWORD}`) if behind auth - never hardcode credentials in JSON
- Starts on a view populated with realistic data (never "Lorem Ipsum" or empty states)
- Performs the single core user action and pauses 2-3 seconds on the magic result

Example `.temp/demo-flow.json`:
```json
{
  "url": "https://app.example.com/login",
  "viewport": { "width": 1280, "height": 720 },
  "steps": [
    { "action": "fill", "selector": "input[name='email']", "value": "${DEMO_EMAIL}" },
    { "action": "fill", "selector": "input[name='password']", "value": "${DEMO_PASSWORD}" },
    { "action": "click", "selector": "button[type='submit']" },
    { "action": "wait", "ms": 2000 },
    { "action": "click", "selector": "[data-testid='run-workflow']" },
    { "action": "wait", "ms": 4000 }
  ]
}
```

### Step 2: Record the demo

```bash
node skills/video-demo/scripts/record_demo.mjs --flow .temp/demo-flow.json --out .temp/product-demo.mp4
```

The script captures 1280x720 video via Playwright, enforces the 3-minute / 100MB YC demo cap, and transcodes to H.264 `.mp4` automatically when `ffmpeg` is available (otherwise outputs `.webm`).

### Step 3: Optional 1-take voiceover merge

Silent product walkthroughs work, but a 60-second raw founder voiceover explaining what is happening on screen is stronger. If the founder records an audio track (`.m4a`/`.wav`/`.mp3`) while watching `.temp/product-demo.mp4`, merge it cleanly with:

```bash
ffmpeg -y -i .temp/product-demo.mp4 -i .temp/voiceover.m4a -c:v copy -c:a aac -shortest .temp/product-demo-final.mp4
```

## Hard rules

- Never suggest AI avatars, lip-sync, or synthetic TTS for the founder video.
- Never write a word-for-word founder video script.
- Never demo a landing page or mocked/unbuilt feature without explicitly flagging it.
- Never store real login passwords in `.temp/demo-flow.json` - always use `${ENV_VAR}` placeholders.
