#!/usr/bin/env python3
"""Audit a raw YC founder video take against YC hard rules and audio/pace quality.

Zero external Python dependencies (stdlib only). Uses ffprobe/ffmpeg if installed.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

BUZZWORDS = (
    "revolutionize",
    "revolutionizing",
    "transform",
    "transforming",
    "synergy",
    "leverage",
    "leveraging",
    "paradigm",
    "ecosystem",
    "next-generation",
    "next-gen",
    "cutting-edge",
    "world-class",
    "best-in-class",
    "seamless",
    "seamlessly",
    "empower",
    "empowering",
    "delve",
    "testament",
    "holistic",
    "disrupt",
    "disrupting",
    "ai-powered platform",
)

MAX_BYTES = 100 * 1024 * 1024  # 100 MB YC upload limit
MAX_FOUNDER_SECONDS = 60.0
MAX_DEMO_SECONDS = 180.0


def run_cmd(cmd: list[str], timeout: int = 30) -> tuple[int, str, str]:
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, check=False)
        return res.returncode, res.stdout, res.stderr
    except Exception as e:
        return 1, "", str(e)


def probe_media(video_path: Path) -> dict:
    if not shutil.which("ffprobe"):
        return {"ffprobe_available": False}
    code, out, err = run_cmd(
        [
            "ffprobe",
            "-v",
            "quiet",
            "-print_format",
            "json",
            "-show_format",
            "-show_streams",
            str(video_path),
        ]
    )
    if code != 0 or not out:
        return {"ffprobe_available": True, "error": err.strip() or "ffprobe failed"}
    data = json.loads(out)
    fmt = data.get("format", {})
    streams = data.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    duration = float(fmt.get("duration") or (v_stream or {}).get("duration") or 0.0)
    return {
        "ffprobe_available": True,
        "duration_sec": round(duration, 2),
        "has_video": v_stream is not None,
        "width": int(v_stream.get("width", 0)) if v_stream else 0,
        "height": int(v_stream.get("height", 0)) if v_stream else 0,
        "video_codec": (v_stream or {}).get("codec_name"),
        "has_audio": a_stream is not None,
        "audio_codec": (a_stream or {}).get("codec_name"),
    }


def analyze_audio(video_path: Path) -> dict:
    if not shutil.which("ffmpeg"):
        return {"ffmpeg_available": False}
    code, _, err = run_cmd(
        [
            "ffmpeg",
            "-i",
            str(video_path),
            "-af",
            "volumedetect,silencedetect=noise=-38dB:d=2.0",
            "-f",
            "null",
            "-",
        ],
        timeout=45,
    )
    mean_m = re.search(r"mean_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", err)
    max_m = re.search(r"max_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", err)
    silences = [float(x) for x in re.findall(r"silence_duration:\s*(\d+(?:\.\d+)?)", err)]
    return {
        "ffmpeg_available": True,
        "mean_volume_db": float(mean_m.group(1)) if mean_m else None,
        "max_volume_db": float(max_m.group(1)) if max_m else None,
        "long_silence_count": len(silences),
        "total_long_silence_sec": round(sum(silences), 2),
    }


def analyze_transcript(transcript_path: Path, duration_sec: float | None) -> dict:
    text = transcript_path.read_text(encoding="utf-8", errors="ignore")
    words = re.findall(r"[A-Za-z0-9'-]+", text)
    low = text.lower()
    hits = [bw for bw in BUZZWORDS if re.search(r"\b" + re.escape(bw) + r"\b", low)]
    wpm = round(len(words) / (duration_sec / 60.0), 1) if (duration_sec and duration_sec > 5) else None
    return {
        "word_count": len(words),
        "wpm": wpm,
        "buzzwords_found": hits,
    }


def evaluate(video_path: Path, kind: str, transcript_path: Path | None) -> dict:
    size_bytes = video_path.stat().st_size
    size_mb = round(size_bytes / (1024 * 1024), 2)
    media = probe_media(video_path)
    audio = analyze_audio(video_path) if media.get("has_audio", True) else {"ffmpeg_available": bool(shutil.which("ffmpeg"))}
    transcript = analyze_transcript(transcript_path, media.get("duration_sec")) if transcript_path else None

    checks = []
    max_sec = MAX_FOUNDER_SECONDS if kind == "founder" else MAX_DEMO_SECONDS

    # 1. File size
    if size_bytes > MAX_BYTES:
        checks.append(("FAIL", f"File is {size_mb} MB (YC limit is 100 MB). Compress with ffmpeg."))
    else:
        checks.append(("PASS", f"File size {size_mb} MB (under 100 MB limit)."))

    # 2. Duration
    dur = media.get("duration_sec")
    if dur is not None:
        if dur > max_sec + 1.0:
            checks.append(("FAIL", f"Duration is {dur}s (YC hard limit for {kind} video is {int(max_sec)}s). Cut {round(dur - max_sec, 1)}s."))
        elif kind == "founder" and dur < 30.0:
            checks.append(("WARN", f"Duration is {dur}s (very short - make sure you covered intro, what you make, why you, and traction)."))
        else:
            checks.append(("PASS", f"Duration {dur}s (within {int(max_sec)}s limit)."))
    elif not media.get("ffprobe_available"):
        checks.append(("WARN", "ffprobe not installed - cannot verify duration/resolution. Install ffmpeg to enable full checks."))

    # 3. Framing
    w, h = media.get("width", 0), media.get("height", 0)
    if w and h:
        if h > w and kind == "founder":
            checks.append(("WARN", f"Portrait video ({w}x{h}). Landscape (16:9) at eye level looks cleaner on partner screens."))
        else:
            checks.append(("PASS", f"Resolution {w}x{h}."))

    # 4. Audio
    if media.get("ffprobe_available") and not media.get("has_audio"):
        if kind == "founder":
            checks.append(("FAIL", "No audio stream detected in founder video."))
        else:
            checks.append(("WARN", "No audio stream in demo video (silent demos are allowed, but a 60s raw voiceover is stronger)."))
    elif audio.get("mean_volume_db") is not None:
        mean_db = audio["mean_volume_db"]
        max_db = audio.get("max_volume_db")
        if mean_db < -30.0:
            checks.append(("FAIL", f"Audio is too quiet/muffled (mean {mean_db} dB). Use AirPods/USB mic or record closer in a quiet room."))
        elif max_db is not None and max_db >= -0.3:
            checks.append(("WARN", f"Audio is clipping (peak {max_db} dB). Step slightly back from the mic."))
        else:
            checks.append(("PASS", f"Audio loudness healthy (mean {mean_db} dB, peak {max_db} dB)."))
        if audio.get("long_silence_count", 0) >= 2:
            checks.append(("WARN", f"Detected {audio['long_silence_count']} pauses >=2s ({audio['total_long_silence_sec']}s total). Keep energy steady."))

    # 5. Transcript checks
    if transcript:
        if transcript["buzzwords_found"]:
            checks.append(("FAIL", f"Buzzwords/AI-speak detected: {', '.join(transcript['buzzwords_found'])}. Use plain English."))
        else:
            checks.append(("PASS", "Transcript free of common buzzwords."))
        wpm = transcript.get("wpm")
        if wpm:
            if wpm > 195:
                checks.append(("WARN", f"Speaking pace is fast ({wpm} WPM). Slow down slightly so partners catch every fact."))
            elif wpm < 110:
                checks.append(("WARN", f"Speaking pace is slow ({wpm} WPM). Tighten dead words so you pack more signal into 60s."))
            else:
                checks.append(("PASS", f"Speaking pace natural ({wpm} WPM)."))

    overall = "FAIL" if any(s == "FAIL" for s, _ in checks) else ("WARN" if any(s == "WARN" for s, _ in checks) else "PASS")
    return {
        "file": str(video_path),
        "kind": kind,
        "overall": overall,
        "size_mb": size_mb,
        "media": media,
        "audio": audio,
        "transcript": transcript,
        "checks": [{"status": s, "detail": d} for s, d in checks],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", help="Path to recorded video (.mp4, .mov, .webm)")
    parser.add_argument("--kind", choices=("founder", "demo"), default="founder", help="Video type (default: founder)")
    parser.add_argument("--transcript", help="Optional path to plain-text transcript")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    video_path = Path(args.video).expanduser().resolve()
    if not video_path.is_file():
        sys.exit(f"FAIL: video file not found: {video_path}")

    t_path = Path(args.transcript).expanduser().resolve() if args.transcript else None
    if t_path and not t_path.is_file():
        sys.exit(f"FAIL: transcript file not found: {t_path}")

    report = evaluate(video_path, args.kind, t_path)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"YC {args.kind.upper()} VIDEO AUDIT: {report['overall']}")
        for item in report["checks"]:
            print(f"[{item['status']}] {item['detail']}")

    if report["overall"] == "FAIL":
        sys.exit(2)


if __name__ == "__main__":
    main()
