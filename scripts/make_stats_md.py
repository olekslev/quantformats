#!/usr/bin/env python3
"""Build STATS.md from the newest data/hf-stats-*.json."""
import glob, json

# format -> (who made the format, engines that run it); from the pages in formats/
INFO = {
    "GGUF": ("ggml / llama.cpp project", "llama.cpp, Ollama, LM Studio, KoboldCpp, many apps"),
    "MLX": ("Apple", "mlx-lm, LM Studio, Ollama (MLX backend)"),
    "GPTQ": ("research paper (IST Austria); GPTQModel", "vLLM, SGLang, Transformers, ExLlama"),
    "AWQ": ("MIT Han Lab", "vLLM, SGLang, Transformers, TensorRT-LLM"),
    "bitsandbytes (NF4/8-bit)": ("Tim Dettmers / bitsandbytes", "Transformers, PEFT, Unsloth"),
    "compressed-tensors": ("Neural Magic / Red Hat (llm-compressor)", "vLLM, SGLang, Transformers"),
    "FP8": ("NVIDIA / Arm / Intel (OCP standard)", "vLLM, SGLang, TensorRT-LLM"),
    "NVFP4": ("NVIDIA", "TensorRT-LLM, vLLM, SGLang, Tortoise"),
    "MXFP4": ("Open Compute Project (AMD, Arm, Intel, Meta, Microsoft, NVIDIA, Qualcomm)", "vLLM, SGLang, llama.cpp, MLX"),
    "INT8 W8A8": ("SmoothQuant (MIT); llm-compressor", "vLLM, TensorRT-LLM"),
    "EXL2": ("turboderp (ExLlamaV2)", "ExLlamaV2, TabbyAPI"),
    "EXL3": ("turboderp (ExLlamaV3)", "ExLlamaV3, TabbyAPI"),
    "EXLR8": ("Kindling AI", "gr8 (DGX Spark)"),
    "FITQ": ("Morrowmake", "TensorFold"),
    "Basalt / STQ": ("jesdga (Basalt)", "Basalt"),
    "GSQ-RCO": ("IST Austria DASLab", "llama.cpp and all GGUF engines"),
    "Ternary": ("PrismML (Bonsai)", "PrismML llama.cpp fork; upstream llama.cpp (Q2_0 only)"),
    "Strata": ("Niko1221 (Strata app)", "Strata"),
}

f = sorted(glob.glob("data/hf-stats-*.json"))[-1]
d = json.load(open(f))
rows = sorted(d["formats"].items(), key=lambda x: -x[1]["downloads_30d"])

def short(n):
    for div, unit in ((1e9, " B"), (1e6, " M"), (1e3, " k")):
        if n >= div:
            return f"{n/div:.1f}{unit}"
    return str(n)

L = [f"# Hugging Face statistics per format\n",
     f"Counted on {d['date']} with [`scripts/hf_stats.py`](scripts/hf_stats.py); this page is built by "
     f"[`scripts/make_stats_md.py`](scripts/make_stats_md.py) (raw data: [`{f}`]({f})).\n",
     "## Repos and downloads\n", "Sorted by downloads in the last 30 days.\n",
     "| Format | Model repos | Uploaders | Downloads (30 days) | Downloads (all time) | Most downloaded repo |",
     "|---|---:|---:|---:|---:|---|"]
for k, v in rows:
    L.append(f"| {k} | {v['repos']:,} | {v['authors_total']:,} | {v['downloads_30d']:,} | "
             f"{v['downloads_all_time']:,} | {v['top'][0] if v['top'] else ''} |")

L += ["\n## Who made the format, and which engines run it\n",
      "| Format | Format made by | Engines that run it |", "|---|---|---|"]
for k, _ in rows:
    a, e = INFO.get(k, ("", ""))
    L.append(f"| {k} | {a} | {e} |")

L += ["\n## Top uploaders per format\n",
      "Uploader = the Hugging Face account in front of the slash. Ranked by downloads in the last 30 days; "
      "in brackets: number of repos, downloads.\n",
      "| Format | 1st | 2nd | 3rd |", "|---|---|---|---|"]
for k, v in rows:
    c = [f"{x['author']} ({x['repos']:,}, {short(x['downloads_30d'])})" for x in v["top_creators"][:3]]
    L.append(f"| {k} | " + " | ".join(c + [""] * (3 - len(c))) + " |")

L.append("""
## How to read this

- **Downloads ≠ users.** Hugging Face counts download requests for a repo (one per `config.json`/weights fetch). Repeated downloads, CI and mirrors all count.
- **The rows overlap.** GSQ-RCO, Ternary and many NVFP4/MXFP4 repos are also GGUF files; NVFP4 and FP8 repos are often stored as compressed-tensors. Don't add the rows up.
- **Two ways of counting.** GGUF, MLX, GPTQ, AWQ, bitsandbytes, compressed-tensors and Strata use the Hugging Face library/tag filter. All others search the repo *name* (e.g. `exl3`, `nvfp4`), so they miss repos that don't name the format and may include a few unrelated repos (e.g. `basalt`, `ternary`, `gsq`).
- **"Format made by"** is who designed the format or method, not who uploads it. The engine lists come from the pages in [`formats/`](formats/) and are not complete.
- **BF16** is left out: almost every original model is BF16, so there is no meaningful count.

To refresh (≈2 minutes, no token needed):

```bash
python3 scripts/hf_stats.py > data/hf-stats-$(date +%F).json && python3 scripts/make_stats_md.py
```
""")
open("STATS.md", "w").write("\n".join(L))
