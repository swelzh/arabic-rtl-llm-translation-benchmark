# Arabic & Persian RTL Bilingual LLM Translation Benchmark + Prompts

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-green.svg)](eval/run_benchmark.py)

An open-source, zero-dependency **prompt library and structural fidelity benchmark** for evaluating local (**Ollama**) and cloud LLMs (**GPT-5, Claude 4.5, Gemini 3.1, DeepSeek V3.2**) on real-world bilingual translation tasks—with a primary focus on **Right-to-Left (RTL) scripts (Arabic `ar`, Persian `fa`)**, academic LaTeX/PDF preservation, technical documentation code blocks, and concise dual subtitles.

## Why This Benchmark Exists

Standard machine translation metrics (like raw BLEU) rarely catch the failures that actually break technical and academic reading for Arabic, Persian, Japanese, Chinese, Korean, Turkish, and Indonesian readers:

1. **Corrupted inline code & CLI commands** (e.g., translating flags inside `` `OLLAMA_ORIGINS="*" ollama serve` ``).
2. **Broken LaTeX formulas & citations** inside arXiv / IEEE two-column PDFs (`$\mathcal{L}(\theta)$`, `p < 0.001`).
3. **RTL / BiDi bracket reversal** when mixing Arabic or Persian prose with English identifiers and numbers.
4. **Chatty LLM preambles** ("Here is your translation:") that ruin browser bilingual injection and SRT caption overlays.

## Repository Structure

```text
├── datasets/
│   └── rtl_academic_tech_benchmark.jsonl   # 24 hard bilingual test cases (ar, fa, ja, zh-TW, ko, tr, id)
├── prompts/
│   ├── arabic-rtl-academic-pdf.md          # Modern Standard Arabic (فصحى) RTL + LaTeX preservation prompt
│   ├── persian-rtl-tech-docs.md            # Persian (فارسی) ZWNJ + RTL technical docs prompt
│   ├── ollama-local-bilingual.md           # Low-latency prompt tuned for local 7B–14B Ollama models
│   └── youtube-dual-subtitles.md           # Concise SRT/YouTube bilingual subtitle prompt
├── enterprise/
│   ├── gpo-deployment-policies.md          # Chrome/Edge/Firefox Enterprise GPO JSON & Saudi/UAE PDPL guide
│   └── glossaries/
│       ├── saudi-gcc-pdpl-islamic-finance.csv  # Saudi Vision 2030, SDAIA PDPL, SAMA, ZATCA, Islamic finance CSV
│       └── gulf-medical-smle-clinical.csv      # Gulf medical schools & SMLE/USMLE bilingual clinical CSV
└── eval/
    └── run_benchmark.py                    # Zero-dependency Python 3 evaluator for Ollama & OpenAI-compatible APIs
```

## Quick Start (Run Locally with Ollama)

1. Start Ollama with a multilingual model such as `qwen2.5:7b` or `gemma3:12b`:

```bash
ollama pull qwen2.5:7b
ollama serve
```

2. Validate the dataset locally (no API calls):

```bash
python3 eval/run_benchmark.py --dry-run
```

3. Run the benchmark against your local Ollama instance (Arabic + Persian RTL subset):

```bash
python3 eval/run_benchmark.py --model qwen2.5:7b --langs ar,fa
```

4. Or evaluate any OpenAI-compatible endpoint (OpenRouter, DeepSeek, OpenAI, vLLM, LM Studio):

```bash
OPENAI_BASE_URL="https://openrouter.ai/api/v1" OPENAI_API_KEY="your-key" python3 eval/run_benchmark.py --model "openai/gpt-5-nano"
```

## What `eval/run_benchmark.py` Scores

| Check | Description |
| :--- | :--- |
| **Token / Code / LaTeX Fidelity** | Verifies every `must_preserve` code span, LaTeX math block, URL, and numeric metric survives verbatim. |
| **RTL Script Presence** | Confirms Arabic/Persian script output (`U+0600–U+06FF`) for RTL targets (`ar`, `fa`). |
| **BiDi Bracket Balance** | Detects unbalanced `()`, `[]`, `{}` caused by mixed LTR/RTL token collisions. |
| **Zero-Preamble Compliance** | Flags conversational preambles that break inline webpage/subtitle rendering. |

## Enterprise PDPL, GPO Deployment & GCC Glossaries

Evaluating AI translation for a company, hospital, bank, or university in Saudi Arabia / UAE / MENA? See [`enterprise/gpo-deployment-policies.md`](enterprise/gpo-deployment-policies.md) for:
- Copy-ready **Google Chrome**, **Microsoft Edge**, and **Firefox Enterprise** silent force-install policies (`ExtensionInstallForcelist` / `policies.json`)
- Open MIT CSV starter glossaries for [Saudi Vision 2030 / SDAIA PDPL / Islamic Finance](enterprise/glossaries/saudi-gcc-pdpl-islamic-finance.csv) and [Gulf Medical Schools / SMLE](enterprise/glossaries/gulf-medical-smle-clinical.csv)
- Links to the downloadable 16-item [Arabic SDAIA PDPL IT Security Checksheet (CSV)](https://deeptranslate.ai/api/security-checksheet?lang=ar&format=csv) and [DeepTranslate for Teams & Company Licensing (SAR/AED/USD ROI)](https://deeptranslate.ai/ar/for-teams)

## Reference Implementation

These RTL preservation heuristics and Ollama / BYOK translation workflows were developed while building **[DeepTranslate (ديب ترانسليت)](https://deeptranslate.ai/ar)** — a bilingual web app and Chrome/Edge/Firefox extension supporting:
- Free (`$0`) BYOK (Bring Your Own API Key) & 100% offline local **Ollama** bilingual translation
- Native **Arabic (`ar`)** & **Persian (`fa`)** RTL webpage and academic PDF translation (50 pages free side-by-side; BabelDOC + OCR for scanned/two-column PDFs)
- Real-time bilingual YouTube subtitles, EPUB/Word/Markdown/SRT local tools, and batch Manga OCR

> *Disclosure: This open-source benchmark and prompt kit is maintained by the developer of DeepTranslate. Contributions, new language test cases (Urdu, Hebrew, Bengali, Sinhala, Thai, Vietnamese), and model leaderboard PRs are warmly welcomed!*

## Contributing

Pull requests adding tricky RTL/BiDi edge cases, new languages, or reproducible Ollama/cloud model benchmark runs are welcome under the MIT License.
