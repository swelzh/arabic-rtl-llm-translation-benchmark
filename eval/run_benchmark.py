#!/usr/bin/env python3
"""
Zero-dependency evaluator for bilingual LLM translation quality:
- Verifies code-span, LaTeX, numeric, and identifier preservation
- Checks RTL script presence & balanced punctuation/brackets for Arabic (ar) and Persian (fa)
- Works with local Ollama (http://localhost:11434/v1) or any OpenAI-compatible endpoint
"""
from __future__ import annotations
import argparse
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

LANG_NAMES = {
    "ar": "Modern Standard Arabic (العربية الفصحى)",
    "fa": "Persian (فارسی)",
    "ja": "Japanese (日本語)",
    "zh-TW": "Traditional Chinese (繁體中文)",
    "ko": "Korean (한국어)",
    "tr": "Turkish (Türkçe)",
    "id": "Indonesian (Bahasa Indonesia)",
}

RTL_LANGS = {"ar", "fa", "ur", "he"}
ARABIC_SCRIPT_RE = re.compile(r"[\u0600-\u06FF]")


def load_dataset(path: Path, langs: set[str] | None = None):
    rows = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            item = json.loads(line)
            if langs and item["target_lang"] not in langs:
                continue
            rows.append(item)
    return rows


def check_balanced_brackets(text: str) -> bool:
    pairs = {"(": ")", "[": "]", "{": "}"}
    stack = []
    for ch in text:
        if ch in pairs:
            stack.append(pairs[ch])
        elif ch in pairs.values():
            if not stack or stack.pop() != ch:
                return False
    return len(stack) == 0


def score_translation(sample: dict, output: str) -> dict:
    must_preserve = sample.get("must_preserve", [])
    preserved = [tok for tok in must_preserve if tok in output]
    missing = [tok for tok in must_preserve if tok not in output]
    preservation_rate = 1.0 if not must_preserve else len(preserved) / len(must_preserve)

    is_rtl = sample["target_lang"] in RTL_LANGS
    has_rtl_script = bool(ARABIC_SCRIPT_RE.search(output)) if is_rtl else True
    brackets_ok = check_balanced_brackets(output)
    non_empty = len(output.strip()) > 0
    no_preamble = not re.match(r"^(here is|translation:|sure[,!]|ترجمة:)", output.strip(), re.I)

    passed = (
        non_empty
        and preservation_rate == 1.0
        and has_rtl_script
        and brackets_ok
        and no_preamble
    )
    return {
        "id": sample["id"],
        "target_lang": sample["target_lang"],
        "category": sample["category"],
        "preservation_rate": round(preservation_rate, 3),
        "missing_tokens": missing,
        "rtl_script_ok": has_rtl_script,
        "brackets_ok": brackets_ok,
        "no_preamble": no_preamble,
        "passed": passed,
    }


def call_openai_compatible(base_url: str, api_key: str, model: str, sample: dict) -> tuple[str, float]:
    target_name = LANG_NAMES.get(sample["target_lang"], sample["target_lang"])
    system_prompt = (
        f"Translate the user text into {target_name}. "
        "Output ONLY the translation with no preamble or commentary. "
        "Preserve every `code span`, $LaTeX formula$, URL, Markdown table structure, and numeric value verbatim."
    )
    payload = json.dumps({
        "model": model,
        "temperature": 0.1,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": sample["source"]},
        ],
    }).encode("utf-8")

    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    req = urllib.request.Request(
        f"{base_url.rstrip('/')}/chat/completions",
        data=payload,
        headers=headers,
        method="POST",
    )
    t0 = time.perf_counter()
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    elapsed = time.perf_counter() - t0
    text = data["choices"][0]["message"]["content"].strip()
    return text, elapsed


def main():
    parser = argparse.ArgumentParser(description="Evaluate LLM bilingual & RTL translation fidelity.")
    parser.add_argument("--dataset", default="datasets/rtl_academic_tech_benchmark.jsonl")
    parser.add_argument("--base-url", default=os.environ.get("OPENAI_BASE_URL", "http://localhost:11434/v1"))
    parser.add_argument("--api-key", default=os.environ.get("OPENAI_API_KEY", "ollama"))
    parser.add_argument("--model", default="qwen2.5:7b")
    parser.add_argument("--langs", default="", help="Comma-separated target languages, e.g. ar,fa")
    parser.add_argument("--dry-run", action="store_true", help="Validate dataset integrity without calling an LLM")
    args = parser.parse_args()

    langs = {x.strip() for x in args.langs.split(",") if x.strip()} or None
    rows = load_dataset(Path(args.dataset), langs)
    if not rows:
        print("No matching benchmark rows found.", file=sys.stderr)
        sys.exit(1)

    if args.dry_run:
        # Sanity-check that every must_preserve token appears in the source text
        bad = []
        for r in rows:
            for tok in r.get("must_preserve", []):
                if tok not in r["source"]:
                    bad.append((r["id"], tok))
        if bad:
            print("Dataset token mismatch:", bad, file=sys.stderr)
            sys.exit(1)
        by_lang = {}
        for r in rows:
            by_lang[r["target_lang"]] = by_lang.get(r["target_lang"], 0) + 1
        print(f"Dataset OK: {len(rows)} samples across {len(by_lang)} target languages: {by_lang}")
        return

    results = []
    total_time = 0.0
    for sample in rows:
        out_text, dt = call_openai_compatible(args.base_url, args.api_key, args.model, sample)
        total_time += dt
        res = score_translation(sample, out_text)
        res["latency_s"] = round(dt, 2)
        results.append(res)
        status = "PASS" if res["passed"] else "FAIL"
        print(f"[{status}] {res['id']:14s} ({res['target_lang']}) | preserve={res['preservation_rate']:.2f} | {dt:.2f}s | missing={res['missing_tokens']}")

    passed = sum(1 for r in results if r["passed"])
    avg_pres = sum(r["preservation_rate"] for r in results) / len(results)
    print("\n--- Summary ---")
    print(f"Model: {args.model} | Passed: {passed}/{len(results)} ({passed/len(results)*100:.1f}%)")
    print(f"Avg token/LaTeX/code preservation: {avg_pres*100:.1f}% | Avg latency: {total_time/len(results):.2f}s")


if __name__ == "__main__":
    main()
