#!/usr/bin/env python3
"""
solvrik_audit.py — Zero-dependency static audit for web/app repositories.
Checks common security, SEO, performance, and anti-slop craft issues derived
from SOLVRIK playbooks.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", ".next", "dist", "build", ".venv", "venv", "__pycache__", "coverage", ".turbo"}
CODE_EXTS = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".css", ".scss", ".html", ".htm", ".vue", ".svelte"}
ENV_EXTS = {".env", ".env.local", ".env.production", ".env.development"}

SECRET_PATTERNS = [
    ("CRITICAL", "secret-key-literal", re.compile(r"\b(sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{20,})\b")),
    ("CRITICAL", "client-exposed-secret-env", re.compile(r"\b(?:NEXT_PUBLIC|VITE|REACT_APP|EXPO_PUBLIC)_[A-Z0-9_]*(?:SECRET|SERVICE_ROLE|PRIVATE_KEY|PASSWORD|API_KEY|ACCESS_TOKEN)\b")),
]

CODE_PATTERNS = [
    ("WARN", "unsafe-eval", re.compile(r"\beval\s*\(|new\s+Function\s*\(")),
    ("WARN", "raw-html-sink", re.compile(r"dangerouslySetInnerHTML|innerHTML\s*=")),
    ("WARN", "secret-in-console-log", re.compile(r"console\.(?:log|info|warn|error)\([^)]*(?:password|secret|token|apiKey|api_key)[^)]*\)", re.I)),
    ("WARN", "express-x-powered-by", re.compile(r"express\s*\(\s*\)")),
    ("INFO", "generic-error-copy", re.compile(r"""["']something went wrong["']""", re.I)),
    ("INFO", "purple-gradient-slop", re.compile(r"(?:from-purple-|via-purple-|to-purple-|from-indigo-|#8b5cf6|#a855f7)", re.I)),
]


def scan_repo(root: Path) -> dict:
    findings = []
    has_og_title = False
    has_og_image = False
    has_reduced_motion = False
    has_css_or_motion = False
    has_express = False
    hides_powered_by = False
    img_without_lazy = 0
    html_files = 0
    scanned_files = 0

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in filenames:
            fp = Path(dirpath) / fname
            rel = str(fp.relative_to(root))

            # Flag committed .env files in public/ or root (warning if not .example)
            if fname.startswith(".env") and not fname.endswith((".example", ".sample", ".template")):
                if "public" in fp.parts:
                    findings.append({"severity": "CRITICAL", "rule": "env-in-public", "file": rel, "line": 0, "msg": "Environment file inside public web directory!"})
                else:
                    findings.append({"severity": "INFO", "rule": "env-file-present", "file": rel, "line": 0, "msg": "Verify this .env file is gitignored and never committed."})
                continue

            if fname == "robots.txt":
                txt = fp.read_text(encoding="utf-8", errors="ignore")
                for i, line in enumerate(txt.splitlines(), 1):
                    if re.search(r"^\s*Disallow:\s*/(?:admin|backup|internal|secret|private|panel)", line, re.I):
                        findings.append({"severity": "WARN", "rule": "robots-path-leak", "file": rel, "line": i, "msg": f"Sensitive path listed in robots.txt: {line.strip()}"})
                continue

            if fp.suffix.lower() not in CODE_EXTS:
                continue
            if fp.stat().st_size > 1_000_000:
                continue

            scanned_files += 1
            txt = fp.read_text(encoding="utf-8", errors="ignore")

            if fp.suffix.lower() in (".html", ".htm"):
                html_files += 1
            if "og:title" in txt or "openGraph" in txt:
                has_og_title = True
            if "og:image" in txt or "openGraph" in txt:
                has_og_image = True
            if re.search(r"@keyframes|transition\s*:|animation\s*:|framer-motion|gsap", txt):
                has_css_or_motion = True
            if "prefers-reduced-motion" in txt or "MotionConfig" in txt or "useReducedMotion" in txt:
                has_reduced_motion = True
            if re.search(r"express\s*\(\s*\)", txt):
                has_express = True
            if re.search(r"disable\s*\(\s*['\"]x-powered-by['\"]\s*\)|helmet\s*\(", txt):
                hides_powered_by = True

            # Count <img> tags lacking loading= attribute (skip hero/priority images)
            for m in re.finditer(r"<img\b[^>]*>", txt, re.I | re.S):
                tag = m.group(0)
                if "loading=" not in tag.lower() and "fetchpriority=" not in tag.lower() and "priority" not in tag.lower():
                    img_without_lazy += 1

            for i, line in enumerate(txt.splitlines(), 1):
                for sev, rule, pat in SECRET_PATTERNS:
                    if pat.search(line):
                        findings.append({"severity": sev, "rule": rule, "file": rel, "line": i, "msg": "Potential secret or client-exposed secret env var detected (value redacted)."})
                for sev, rule, pat in CODE_PATTERNS:
                    if rule == "express-x-powered-by":
                        continue
                    if pat.search(line):
                        findings.append({"severity": sev, "rule": rule, "file": rel, "line": i, "msg": f"Matched `{rule}` pattern."})

    if has_express and not hides_powered_by:
        findings.append({"severity": "WARN", "rule": "express-x-powered-by", "file": ".", "line": 0, "msg": "Express detected without `app.disable('x-powered-by')` or `helmet()`."})
    if html_files > 0 and not (has_og_title and has_og_image):
        findings.append({"severity": "WARN", "rule": "missing-og-tags", "file": ".", "line": 0, "msg": "Missing Open Graph metadata (`og:title` / `og:image`) for WhatsApp/social previews."})
    if has_css_or_motion and not has_reduced_motion:
        findings.append({"severity": "WARN", "rule": "missing-reduced-motion", "file": ".", "line": 0, "msg": "Animations detected without `prefers-reduced-motion` fallback."})
    if img_without_lazy > 0:
        findings.append({"severity": "INFO", "rule": "img-lazy-hint", "file": ".", "line": 0, "msg": f"{img_without_lazy} <img> tag(s) lack `loading=\"lazy\"` or `fetchpriority=\"high\"`."})

    counts = {
        "CRITICAL": sum(1 for f in findings if f["severity"] == "CRITICAL"),
        "WARN": sum(1 for f in findings if f["severity"] == "WARN"),
        "INFO": sum(1 for f in findings if f["severity"] == "INFO"),
    }
    verdict = "FAIL" if counts["CRITICAL"] > 0 else "PASS"
    return {
        "root": str(root),
        "scanned_files": scanned_files,
        "counts": counts,
        "verdict": verdict,
        "findings": findings,
    }


def main():
    parser = argparse.ArgumentParser(description="SOLVRIK static production audit")
    parser.add_argument("path", nargs="?", default=".", help="Project directory to scan")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    target = Path(args.path).resolve()
    if not target.is_dir():
        print(f"Error: directory not found: {target}", file=sys.stderr)
        sys.exit(2)

    report = scan_repo(target)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"SOLVRIK Audit: {report['root']} ({report['scanned_files']} code files scanned)")
        print(f"CRITICAL={report['counts']['CRITICAL']}  WARN={report['counts']['WARN']}  INFO={report['counts']['INFO']}")
        for f in report["findings"][:60]:
            loc = f"{f['file']}:{f['line']}" if f["line"] else f["file"]
            print(f"  [{f['severity']:8s}] {f['rule']:25s} {loc} — {f['msg']}")
        if len(report["findings"]) > 60:
            print(f"  ... ({len(report['findings']) - 60} more findings; use --json for full list)")
        print(f"VERDICT: {report['verdict']}")
    sys.exit(1 if report["verdict"] == "FAIL" else 0)


if __name__ == "__main__":
    main()
