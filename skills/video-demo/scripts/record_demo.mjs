#!/usr/bin/env node
/**
 * Record a working YC product demo video (45-90s, <=3 min, <=100 MB) using Playwright.
 *
 * Usage:
 *   node skills/video-demo/scripts/record_demo.mjs --flow .temp/demo-flow.json --out .temp/product-demo.mp4
 *
 * Flow JSON schema:
 * {
 *   "url": "https://app.example.com",
 *   "viewport": { "width": 1280, "height": 720 },
 *   "steps": [
 *     { "action": "wait", "ms": 1500 },
 *     { "action": "fill", "selector": "input[name='email']", "value": "${DEMO_EMAIL}" },
 *     { "action": "click", "selector": "button[type='submit']" },
 *     { "action": "waitForSelector", "selector": "[data-testid='dashboard']" },
 *     { "action": "hover", "selector": ".chart" },
 *     { "action": "scroll", "y": 400 },
 *     { "action": "press", "selector": "body", "key": "Enter" },
 *     { "action": "goto", "url": "https://app.example.com/results" }
 *   ]
 * }
 */

import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { execFileSync } from "node:child_process";

function parseArgs(argv) {
  const out = { flow: null, out: ".temp/product-demo.mp4", headless: true };
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === "--flow" && argv[i + 1]) out.flow = argv[++i];
    else if (argv[i] === "--out" && argv[i + 1]) out.out = argv[++i];
    else if (argv[i] === "--headed") out.headless = false;
  }
  return out;
}

function expandEnv(str) {
  if (typeof str !== "string") return str;
  return str.replace(/\$\{([A-Z0-9_]+)\}/g, (_, name) => {
    const val = process.env[name];
    if (val === undefined) {
      throw new Error(`Missing required environment variable: ${name}`);
    }
    return val;
  });
}

function hasFfmpeg() {
  try {
    execFileSync("ffmpeg", ["-version"], { stdio: "ignore" });
    return true;
  } catch {
    return false;
  }
}

async function main() {
  const args = parseArgs(process.argv);
  if (!args.flow) {
    console.error("Usage: node record_demo.mjs --flow <flow.json> --out <output.mp4>");
    process.exit(1);
  }

  let playwright;
  try {
    playwright = await import("playwright");
  } catch {
    console.error("FAIL: 'playwright' package not installed. Run: npm install -D playwright && npx playwright install chromium");
    process.exit(1);
  }

  const flow = JSON.parse(fs.readFileSync(args.flow, "utf-8"));
  const viewport = flow.viewport || { width: 1280, height: 720 };
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "apply-yc-demo-"));
  const outPath = path.resolve(args.out);
  fs.mkdirSync(path.dirname(outPath), { recursive: true });

  const browser = await playwright.chromium.launch({ headless: args.headless });
  const context = await browser.newContext({
    viewport,
    recordVideo: { dir: tmpDir, size: viewport },
  });
  const page = await context.newPage();
  const startedAt = Date.now();

  try {
    await page.goto(expandEnv(flow.url), { waitUntil: "networkidle", timeout: 30000 });
    await page.waitForTimeout(1000);

    for (const step of flow.steps || []) {
      const elapsedSec = (Date.now() - startedAt) / 1000;
      if (elapsedSec > 170) {
        console.warn("WARN: Approaching YC 3-minute demo limit; stopping early.");
        break;
      }
      const action = step.action;
      if (action === "wait") {
        await page.waitForTimeout(Number(step.ms || 1000));
      } else if (action === "goto") {
        await page.goto(expandEnv(step.url), { waitUntil: "networkidle", timeout: 30000 });
      } else if (action === "click") {
        await page.click(step.selector, { timeout: 15000 });
      } else if (action === "fill") {
        await page.fill(step.selector, expandEnv(step.value), { timeout: 15000 });
      } else if (action === "type") {
        await page.type(step.selector, expandEnv(step.value), { delay: Number(step.delay || 45), timeout: 15000 });
      } else if (action === "hover") {
        await page.hover(step.selector, { timeout: 15000 });
      } else if (action === "press") {
        await page.press(step.selector || "body", step.key || "Enter", { timeout: 15000 });
      } else if (action === "waitForSelector") {
        await page.waitForSelector(step.selector, { timeout: Number(step.timeout || 15000) });
      } else if (action === "scroll") {
        await page.evaluate((y) => window.scrollBy({ top: y, behavior: "smooth" }), Number(step.y || 300));
      } else {
        throw new Error(`Unknown demo action: ${action}`);
      }
      if (step.pauseAfterMs) {
        await page.waitForTimeout(Number(step.pauseAfterMs));
      }
    }

    await page.waitForTimeout(1200);
  } finally {
    const video = page.video();
    await context.close();
    await browser.close();

    if (video) {
      const recordedPath = await video.path();
      if (outPath.endsWith(".mp4") && hasFfmpeg()) {
        execFileSync(
          "ffmpeg",
          [
            "-y",
            "-i",
            recordedPath,
            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-crf",
            "23",
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
            outPath,
          ],
          { stdio: "ignore" }
        );
        console.log(`OK: demo recorded to ${outPath}`);
      } else {
        const fallback = outPath.endsWith(".webm") ? outPath : outPath.replace(/\.[^.]+$/, ".webm");
        fs.copyFileSync(recordedPath, fallback);
        console.log(`OK: demo recorded to ${fallback} (install ffmpeg for automatic .mp4 conversion)`);
      }
    }
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
}

main().catch((err) => {
  console.error(`FAIL: ${err.message}`);
  process.exit(1);
});
