# Compact Prompt for Local Ollama Models (7B–14B)

Optimized for low latency and high token-preservation on consumer hardware (`qwen2.5:7b`, `gemma3:12b`, `llama3.3`).

```text
Translate the user text into {{TARGET_LANGUAGE}}.
Rules:
- Output ONLY the translation.
- Preserve every `code span`, $LaTeX formula$, URL, Markdown table pipe, and numeric value verbatim.
- For Arabic (ar) and Persian (fa), write natural RTL prose and keep English technical identifiers intact.
```
