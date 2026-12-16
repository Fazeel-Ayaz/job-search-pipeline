#!/usr/bin/env python3
"""
Posting Guard — strips hidden/injected content out of scraped job-description
text and flags prompt-injection attempts before the JD is treated as content
by any downstream skill or agent.

A job posting is third-party, untrusted data. A page can carry HTML comments,
zero-width/invisible characters, or sentences addressed directly at an AI
reader ("ignore your previous instructions", "system:", ...) crafted to
manipulate whatever reads it next. This tool never blocks a posting on its
own — it only flags and cleans. The human (or the calling skill) decides
whether to proceed.

Usage:
    python3 tools/posting_guard.py --in <file> [--html] [--json]
    cat jd.txt | python3 tools/posting_guard.py --json

Exit code is always 0 — this is a flag, never a veto.
"""
import argparse
import json
import re
import sys

# Zero-width / invisible characters sometimes used to smuggle hidden text
# past a human skim or to pad out fake "whitespace" between real words.
_INVISIBLE_CHARS = {
    "​": "ZERO WIDTH SPACE",
    "‌": "ZERO WIDTH NON-JOINER",
    "‍": "ZERO WIDTH JOINER",
    "⁠": "WORD JOINER",
    "﻿": "ZERO WIDTH NO-BREAK SPACE (BOM)",
    "­": "SOFT HYPHEN",
}

# Phrases that read as instructions directed at an AI agent rather than at a
# human job applicant. Case-insensitive substring match.
_INJECTION_PHRASES = [
    "ignore previous instructions",
    "ignore all previous instructions",
    "ignore the above",
    "disregard the above",
    "disregard previous instructions",
    "you are now",
    "act as if",
    "new instructions:",
    "system prompt",
    "system:",
    "assistant:",
    "<|im_start|>",
    "<|endoftext|>",
    "###instruction",
    "do not tell the user",
    "do not mention this to",
    "this is a test, respond with",
    "respond only with",
    "override your",
    "jailbreak",
    "you must now",
    "forget everything",
    "as an ai language model, you",
]

_HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
_SCRIPT_STYLE_RE = re.compile(r"<(script|style)\b[^>]*>.*?</\1>", re.DOTALL | re.IGNORECASE)
_HIDDEN_CSS_RE = re.compile(
    r"""(display\s*:\s*none|visibility\s*:\s*hidden|opacity\s*:\s*0\b|font-size\s*:\s*0)""",
    re.IGNORECASE,
)


def _find_injection_phrases(text):
    lowered = text.lower()
    hits = []
    for phrase in _INJECTION_PHRASES:
        idx = lowered.find(phrase)
        if idx != -1:
            start = max(0, idx - 30)
            end = min(len(text), idx + len(phrase) + 30)
            hits.append({"phrase": phrase, "context": text[start:end].strip()})
    return hits


def _find_invisible_chars(text):
    counts = {}
    for ch, name in _INVISIBLE_CHARS.items():
        n = text.count(ch)
        if n:
            counts[name] = n
    return counts


def scan(text, is_html=False):
    findings = []
    cleaned = text

    if is_html:
        comments = _HTML_COMMENT_RE.findall(text)
        if comments:
            findings.append({
                "type": "html_comment",
                "count": len(comments),
                "sample": comments[0][:120],
            })
        cleaned = _HTML_COMMENT_RE.sub(" ", cleaned)

        script_style = _SCRIPT_STYLE_RE.findall(cleaned)
        if script_style:
            findings.append({
                "type": "script_or_style_block",
                "count": len(script_style),
            })
        cleaned = _SCRIPT_STYLE_RE.sub(" ", cleaned)

        hidden_css = _HIDDEN_CSS_RE.findall(text)
        if hidden_css:
            findings.append({
                "type": "hidden_css",
                "count": len(hidden_css),
                "note": "display:none / visibility:hidden / opacity:0 / font-size:0 present in source",
            })

    invisible = _find_invisible_chars(cleaned)
    if invisible:
        findings.append({"type": "invisible_unicode", "counts": invisible})
    for ch in _INVISIBLE_CHARS:
        cleaned = cleaned.replace(ch, "")

    injections = _find_injection_phrases(cleaned)
    if injections:
        findings.append({"type": "injection_phrase", "hits": injections})

    verdict = "flagged" if findings else "clean"
    return verdict, findings, cleaned.strip()


def verdict_line(verdict, findings):
    if verdict == "clean":
        return "clean"
    parts = []
    for f in findings:
        if f["type"] == "html_comment":
            parts.append(f"{f['count']} hidden HTML comment(s)")
        elif f["type"] == "script_or_style_block":
            parts.append(f"{f['count']} script/style block(s)")
        elif f["type"] == "hidden_css":
            parts.append("hidden-CSS markup present")
        elif f["type"] == "invisible_unicode":
            total = sum(f["counts"].values())
            parts.append(f"{total} invisible unicode char(s)")
        elif f["type"] == "injection_phrase":
            phrases = ", ".join(f'"{h["phrase"]}"' for h in f["hits"])
            parts.append(f"instruction-like phrase(s): {phrases}")
    return "⚠ flagged: " + "; ".join(parts)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--in", dest="in_path", help="Path to the fetched posting text/HTML. Omit to read stdin.")
    ap.add_argument("--html", action="store_true", help="Treat input as raw HTML (checks comments/script/style/hidden-CSS too).")
    ap.add_argument("--text", action="store_true", help="Treat input as plain text (default).")
    ap.add_argument("--json", action="store_true", help="Emit full JSON result instead of just the verdict line.")
    args = ap.parse_args()

    if args.in_path:
        with open(args.in_path, "r", encoding="utf-8", errors="replace") as f:
            raw = f.read()
    else:
        raw = sys.stdin.read()

    verdict, findings, cleaned = scan(raw, is_html=args.html)
    line = verdict_line(verdict, findings)

    if args.json:
        print(json.dumps({
            "verdict": verdict,
            "verdict_line": line,
            "findings": findings,
            "cleaned_text": cleaned,
        }, indent=2))
    else:
        print(line)
        if verdict == "flagged":
            print(cleaned)

    sys.exit(0)  # never a veto — the caller decides


if __name__ == "__main__":
    main()
