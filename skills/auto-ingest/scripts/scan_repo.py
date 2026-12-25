#!/usr/bin/env python3
"""Scan a local git repository or public GitHub URL to pre-fill FOUNDER_PROFILE.

Zero external dependencies (Python 3 stdlib only).
Never reads .env files, private keys, or secret values.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SKIP_DIRS = {
    ".git",
    "node_modules",
    "dist",
    "build",
    ".next",
    ".nuxt",
    ".svelte-kit",
    "__pycache__",
    ".venv",
    "venv",
    "env",
    "target",
    "vendor",
    ".turbo",
    ".cache",
    "coverage",
    ".temp",
    ".playwright-mcp",
}

EXT_TO_LANG = {
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".mjs": "JavaScript",
    ".py": "Python",
    ".rs": "Rust",
    ".go": "Go",
    ".rb": "Ruby",
    ".java": "Java",
    ".kt": "Kotlin",
    ".swift": "Swift",
    ".cs": "C#",
    ".cpp": "C++",
    ".cc": "C++",
    ".c": "C",
    ".php": "PHP",
    ".ex": "Elixir",
    ".exs": "Elixir",
    ".sql": "SQL",
    ".sh": "Shell",
    ".dart": "Dart",
    ".sol": "Solidity",
}

AI_SDK_PATTERNS = {
    "openai": "OpenAI API",
    "anthropic": "Anthropic Claude API",
    "@anthropic-ai/sdk": "Anthropic Claude API",
    "@google/genai": "Google Gemini API",
    "google-genai": "Google Gemini API",
    "google-generativeai": "Google Gemini API",
    "ai": "Vercel AI SDK",
    "@ai-sdk/": "Vercel AI SDK",
    "langchain": "LangChain",
    "langgraph": "LangGraph",
    "llama-index": "LlamaIndex",
    "llamaindex": "LlamaIndex",
    "torch": "PyTorch",
    "transformers": "HuggingFace Transformers",
    "vllm": "vLLM",
    "ollama": "Ollama",
    "replicate": "Replicate",
    "groq": "Groq",
    "pinecone": "Pinecone",
    "qdrant": "Qdrant",
    "pgvector": "pgvector",
    "chromadb": "Chroma",
    "weaviate": "Weaviate",
    "elevenlabs": "ElevenLabs",
    "deepgram": "Deepgram",
    "whisper": "Whisper",
    "@modelcontextprotocol": "MCP",
    "mcp": "MCP",
}

AI_TOOL_FILES = {
    "CLAUDE.md": "Claude Code",
    ".claude": "Claude Code",
    ".claude-plugin": "Claude Code",
    ".cursorrules": "Cursor",
    ".cursor": "Cursor",
    ".codex": "OpenAI Codex",
    ".agents": "Agent Skills (Antigravity/Codex)",
    ".antigravity-plugin": "Google Antigravity",
    "GEMINI.md": "Google Antigravity / Gemini CLI",
    "AGENTS.md": "Multi-agent (Codex/Cursor/Antigravity)",
    ".windsurfrules": "Windsurf",
    ".github/copilot-instructions.md": "GitHub Copilot",
    ".aider.conf.yml": "Aider",
}

KEY_FRAMEWORKS = {
    "next": "Next.js",
    "react": "React",
    "vue": "Vue",
    "nuxt": "Nuxt",
    "svelte": "Svelte",
    "express": "Express",
    "fastify": "Fastify",
    "hono": "Hono",
    "nestjs": "NestJS",
    "@nestjs/core": "NestJS",
    "tailwindcss": "Tailwind CSS",
    "prisma": "Prisma",
    "drizzle-orm": "Drizzle ORM",
    "@supabase/supabase-js": "Supabase",
    "firebase": "Firebase",
    "stripe": "Stripe",
    "playwright": "Playwright",
    "electron": "Electron",
    "react-native": "React Native",
    "expo": "Expo",
    "fastapi": "FastAPI",
    "django": "Django",
    "flask": "Flask",
    "sqlalchemy": "SQLAlchemy",
    "celery": "Celery",
    "pydantic": "Pydantic",
    "streamlit": "Streamlit",
    "gradio": "Gradio",
    "axum": "Axum",
    "actix-web": "Actix Web",
    "tokio": "Tokio",
    "gin-gonic/gin": "Gin",
    "rails": "Ruby on Rails",
}


def run_git(repo_dir: Path, args: list[str]) -> str:
    try:
        res = subprocess.run(
            ["git", "-C", str(repo_dir), *args],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        return res.stdout.strip() if res.returncode == 0 else ""
    except Exception:
        return ""


def safe_read(path: Path, max_bytes: int = 120_000) -> str:
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read(max_bytes)
    except Exception:
        return ""


def detect_languages(repo_dir: Path) -> tuple[dict[str, int], int]:
    counts: collections.Counter[str] = collections.Counter()
    total_files = 0
    for root, dirs, files in os.walk(repo_dir):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fname in files:
            if fname.startswith(".env"):
                continue
            ext = Path(fname).suffix.lower()
            if ext in EXT_TO_LANG:
                counts[EXT_TO_LANG[ext]] += 1
                total_files += 1
    return dict(counts.most_common(8)), total_files


def collect_dependencies(repo_dir: Path) -> tuple[list[str], str]:
    deps: list[str] = []
    pkg_desc = ""

    # package.json (root + shallow apps/packages)
    pkg_paths = [repo_dir / "package.json"]
    for sub in ("apps", "packages", "web", "frontend", "backend", "api", "server"):
        sub_dir = repo_dir / sub
        if sub_dir.is_dir():
            if (sub_dir / "package.json").is_file():
                pkg_paths.append(sub_dir / "package.json")
            for child in sorted(sub_dir.iterdir())[:10]:
                if child.is_dir() and (child / "package.json").is_file():
                    pkg_paths.append(child / "package.json")

    for p in pkg_paths:
        if not p.is_file():
            continue
        try:
            data = json.loads(safe_read(p))
            if not pkg_desc and isinstance(data.get("description"), str):
                pkg_desc = data["description"].strip()
            for key in ("dependencies", "devDependencies"):
                if isinstance(data.get(key), dict):
                    deps.extend(data[key].keys())
        except Exception:
            pass

    # Python: pyproject.toml / requirements.txt
    for py_file in (repo_dir / "pyproject.toml", repo_dir / "requirements.txt"):
        if py_file.is_file():
            text = safe_read(py_file)
            if py_file.name == "pyproject.toml" and not pkg_desc:
                m = re.search(r'^\s*description\s*=\s*"([^"]+)"', text, re.M)
                if m:
                    pkg_desc = m.group(1).strip()
            for token in re.findall(r"[A-Za-z0-9_@/-]{2,50}", text):
                deps.append(token.lower())

    # Rust / Go / Ruby
    for other in (repo_dir / "Cargo.toml", repo_dir / "go.mod", repo_dir / "Gemfile"):
        if other.is_file():
            text = safe_read(other)
            for token in re.findall(r"[A-Za-z0-9_./-]{2,60}", text):
                deps.append(token.lower())

    return deps, pkg_desc


def detect_stack(repo_dir: Path, deps: list[str]) -> dict:
    dep_set = {d.lower() for d in deps}
    frameworks: list[str] = []
    ai_sdks: list[str] = []

    for key, label in KEY_FRAMEWORKS.items():
        if key in dep_set and label not in frameworks:
            frameworks.append(label)

    for key, label in AI_SDK_PATTERNS.items():
        if any(d == key or d.startswith(key) for d in dep_set):
            if label not in ai_sdks:
                ai_sdks.append(label)

    infra: list[str] = []
    infra_checks = [
        ("Dockerfile", "Docker"),
        ("docker-compose.yml", "Docker Compose"),
        ("docker-compose.yaml", "Docker Compose"),
        ("vercel.json", "Vercel"),
        ("fly.toml", "Fly.io"),
        ("railway.json", "Railway"),
        ("render.yaml", "Render"),
        ("wrangler.toml", "Cloudflare Workers"),
        ("wrangler.jsonc", "Cloudflare Workers"),
        ("supabase", "Supabase"),
        ("terraform", "Terraform"),
        (".github/workflows", "GitHub Actions"),
    ]
    for rel, label in infra_checks:
        if (repo_dir / rel).exists() and label not in infra:
            infra.append(label)

    ai_coding_tools: list[str] = []
    for rel, label in AI_TOOL_FILES.items():
        if (repo_dir / rel).exists() and label not in ai_coding_tools:
            ai_coding_tools.append(label)

    return {
        "frameworks": frameworks,
        "ai_models_and_sdks": ai_sdks,
        "infra": infra,
        "ai_coding_tools": ai_coding_tools,
    }


def detect_git_velocity(repo_dir: Path) -> dict:
    if not (repo_dir / ".git").exists():
        return {"is_git_repo": False}

    remote = run_git(repo_dir, ["remote", "get-url", "origin"])
    # Strip embedded credentials from remote URL if any
    remote = re.sub(r"https?://[^/@]+@", "https://", remote)

    total_commits = run_git(repo_dir, ["rev-list", "--count", "HEAD"])
    first_date = run_git(repo_dir, ["log", "--reverse", "--format=%cs", "-n", "1"])
    last_date = run_git(repo_dir, ["log", "--format=%cs", "-n", "1"])
    c30 = run_git(repo_dir, ["rev-list", "--count", "--since=30 days ago", "HEAD"])
    c90 = run_git(repo_dir, ["rev-list", "--count", "--since=90 days ago", "HEAD"])
    tags_raw = run_git(repo_dir, ["tag", "--sort=-creatordate"])
    tags = [t for t in tags_raw.splitlines() if t]

    shortlog_raw = run_git(repo_dir, ["shortlog", "-sn", "--no-merges", "HEAD"])
    contributors = []
    total_non_merge = 0
    for line in shortlog_raw.splitlines()[:10]:
        m = re.match(r"\s*(\d+)\s+(.+)", line)
        if m:
            cnt = int(m.group(1))
            total_non_merge += cnt
            contributors.append({"name": m.group(2).strip(), "commits": cnt})
    for c in contributors:
        c["share_pct"] = round(100.0 * c["commits"] / max(total_non_merge, 1), 1)

    recent_subjects = [
        s.strip()
        for s in run_git(repo_dir, ["log", "--no-merges", "--format=%s", "-n", "8"]).splitlines()
        if s.strip()
    ]

    return {
        "is_git_repo": True,
        "remote_url": remote,
        "total_commits": int(total_commits) if total_commits.isdigit() else 0,
        "first_commit_date": first_date,
        "last_commit_date": last_date,
        "commits_last_30d": int(c30) if c30.isdigit() else 0,
        "commits_last_90d": int(c90) if c90.isdigit() else 0,
        "release_tags_count": len(tags),
        "recent_tags": tags[:5],
        "contributors": contributors,
        "recent_commit_subjects": recent_subjects,
    }


def extract_readme_and_voice(repo_dir: Path) -> dict:
    for name in ("README.md", "readme.md", "README.MD", "README.txt"):
        p = repo_dir / name
        if p.is_file():
            text = safe_read(p, max_bytes=20_000)
            lines = [ln.strip() for ln in text.splitlines()]
            title = next((ln.lstrip("# ").strip() for ln in lines if ln.startswith("#")), "")
            # Strip badges/HTML/code blocks for clean voice sample
            cleaned = re.sub(r"```.*?```", "", text, flags=re.S)
            cleaned = re.sub(r"<[^>]+>", "", cleaned)
            cleaned = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", cleaned)
            paragraphs = [
                re.sub(r"\s+", " ", para).strip()
                for para in re.split(r"\n\s*\n", cleaned)
                if para.strip() and not para.strip().startswith("#") and not para.strip().startswith("|")
            ]
            return {
                "readme_file": name,
                "readme_title": title,
                "voice_excerpt": " ".join(paragraphs[:3])[:600],
            }
    return {"readme_file": None, "readme_title": "", "voice_excerpt": ""}


def detect_local_agent_sessions() -> dict:
    home = Path.home()
    found = {}
    checks = {
        "claude_code": home / ".claude" / "projects",
        "cursor": home / ".cursor",
        "codex": home / ".codex",
        "antigravity": home / ".gemini" / "antigravity-cli",
    }
    for name, path in checks.items():
        try:
            found[name] = path.exists()
        except OSError:
            found[name] = False
    return {
        "local_agent_dirs_present": [k for k, v in found.items() if v],
        "paxel_eligible": any(found[k] for k in ("claude_code", "cursor", "codex")),
        "paxel_url": "https://paxel.ycombinator.com",
    }


def resolve_repo(target: str) -> tuple[Path, str | None]:
    if re.match(r"^https?://", target) or target.startswith("git@"):
        tmp = tempfile.mkdtemp(prefix="apply-yc-scan-")
        res = subprocess.run(
            ["git", "clone", "--filter=blob:none", "--no-checkout", target, tmp],
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        if res.returncode != 0:
            # Fallback to standard shallow clone if partial clone unsupported
            shutil.rmtree(tmp, ignore_errors=True)
            tmp = tempfile.mkdtemp(prefix="apply-yc-scan-")
            res2 = subprocess.run(
                ["git", "clone", "--depth=200", target, tmp],
                capture_output=True,
                text=True,
                timeout=90,
                check=False,
            )
            if res2.returncode != 0:
                shutil.rmtree(tmp, ignore_errors=True)
                sys.exit(f"FAIL: could not clone {target}: {res2.stderr.strip()}")
        else:
            subprocess.run(["git", "-C", tmp, "checkout"], capture_output=True, check=False)
        return Path(tmp), tmp
    path = Path(target).expanduser().resolve()
    if not path.is_dir():
        sys.exit(f"FAIL: directory not found: {path}")
    return path, None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="Local repo path or public GitHub URL")
    parser.add_argument("--out", help="Write JSON output to file")
    args = parser.parse_args()

    repo_dir, tmp_dir = resolve_repo(args.target)
    try:
        languages, code_files = detect_languages(repo_dir)
        deps, pkg_desc = collect_dependencies(repo_dir)
        stack = detect_stack(repo_dir, deps)
        git_info = detect_git_velocity(repo_dir)
        readme = extract_readme_and_voice(repo_dir)
        sessions = detect_local_agent_sessions()

        result = {
            "scanned_at": dt.date.today().isoformat(),
            "repo_name": repo_dir.name,
            "package_description": pkg_desc,
            "code_files_count": code_files,
            "languages": languages,
            "stack": stack,
            "git": git_info,
            "readme": readme,
            "ai_session_readiness": sessions,
        }
    finally:
        if tmp_dir:
            shutil.rmtree(tmp_dir, ignore_errors=True)

    payload = json.dumps(result, indent=2)
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload + "\n", encoding="utf-8")
        print(f"OK: wrote repo scan to {out_path}")
    else:
        print(payload)


if __name__ == "__main__":
    main()
