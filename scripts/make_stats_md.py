#!/usr/bin/env python3
"""Write the statistics tables into README.md (between the stats markers) from the newest
data/hf-stats-*.json, and sort the README overview table by downloads."""
import glob, json, re

# format -> (who made the format, engines that run it); from the pages in formats/
INFO = {
    "GGUF": ("ggml / llama.cpp project", "llama.cpp, Ollama, LM Studio, KoboldCpp, many apps"),
    "MLX": ("Apple", "mlx-lm, LM Studio, Ollama (MLX backend), TensorFold"),
    "GPTQ": ("research paper (IST Austria); GPTQModel", "vLLM, SGLang, Transformers, ExLlama"),
    "AWQ": ("MIT Han Lab", "vLLM, SGLang, Transformers, TensorRT-LLM"),
    "bitsandbytes (NF4/8-bit)": ("Tim Dettmers / bitsandbytes", "Transformers, PEFT, Unsloth"),
    "compressed-tensors": ("Neural Magic / Red Hat (llm-compressor)", "vLLM, SGLang, Transformers"),
    "FP8": ("NVIDIA / Arm / Intel (OCP standard)", "vLLM, SGLang, TensorRT-LLM, TensorFold"),
    "NVFP4": ("NVIDIA", "TensorRT-LLM, vLLM, SGLang, TensorFold"),
    "MXFP4": ("Open Compute Project (AMD, Arm, Intel, Meta, Microsoft, NVIDIA, Qualcomm)", "vLLM, SGLang, llama.cpp, MLX, TensorFold"),
    "INT8 W8A8": ("SmoothQuant (MIT); llm-compressor", "vLLM, TensorRT-LLM"),
    "EXL2": ("turboderp (ExLlamaV2)", "ExLlamaV2, TabbyAPI"),
    "EXL3": ("turboderp (ExLlamaV3)", "ExLlamaV3, TabbyAPI, TensorFold"),
    "EXLR8": ("Kindling AI", "gr8 (DGX Spark), TensorFold"),
    "FITQ": ("Morrowmake", "TensorFold"),
    "Basalt / STQ": ("jesdga (Basalt)", "Basalt"),
    "GSQ-RCO": ("IST Austria DASLab", "llama.cpp and all GGUF engines"),
    "Ternary": ("PrismML (Bonsai)", "PrismML llama.cpp fork; upstream llama.cpp (Q2_0 only)"),
    "Strata": ("Niko1221 (Strata app)", "Strata"),
}

PAGES = {"GGUF": "gguf", "MLX": "mlx", "GPTQ": "gptq", "AWQ": "awq", "bitsandbytes (NF4/8-bit)": "bnb-nf4",
         "compressed-tensors": "compressed-tensors", "FP8": "fp8", "NVFP4": "nvfp4", "MXFP4": "mxfp4",
         "INT8 W8A8": "int8-w8a8", "EXL3": "exl3", "EXLR8": "exlr8", "FITQ": "fitq", "Basalt / STQ": "basalt-stq",
         "GSQ-RCO": "gsq-rco", "Ternary": "ternary-bonsai", "Strata": "strata"}

f = sorted(glob.glob("data/hf-stats-*.json"))[-1]
d = json.load(open(f))
rows = sorted(d["formats"].items(), key=lambda x: -x[1]["downloads_30d"])

def short(n):
    for div, unit in ((1e9, " B"), (1e6, " M"), (1e3, " k")):
        if n >= div:
            return f"{n/div:.1f}{unit}"
    return str(n)

def combined_table(prefix=""):
    t = ["| Format | Made by | Engines that run it | Model repos | Downloads (30 days) | Downloads (all time) |",
         "|---|---|---|---:|---:|---:|"]
    for k, v in rows:
        a, e = INFO.get(k, ("", ""))
        name = f"[{k}]({prefix}formats/{PAGES[k]}.md)" if k in PAGES else k
        t.append(f"| {name} | {a} | {e} | {v['repos']:,} | {short(v['downloads_30d'])} | {short(v['downloads_all_time'])} |")
    return t

dl = {PAGES[k]: v["downloads_30d"] for k, v in rows if k in PAGES}

B = [f"Model repos and downloads on Hugging Face, counted on {d['date']} with "
     f"[`scripts/hf_stats.py`](scripts/hf_stats.py) (raw data: [`{f}`]({f})). "
     "Sorted by downloads in the last 30 days.", ""]
B += combined_table()
B += ["", "### Uploaders", "",
      "Uploader = the Hugging Face account in front of the slash. Top 3 ranked by downloads in the last 30 days; "
      "in brackets: number of repos, downloads.", "",
      "| Format | Uploaders | 1st | 2nd | 3rd | Most downloaded repo |", "|---|---:|---|---|---|---|"]
for k, v in rows:
    c = [f"{x['author']} ({x['repos']:,}, {short(x['downloads_30d'])})" for x in v["top_creators"][:3]]
    B.append(f"| {k} | {v['authors_total']:,} | " + " | ".join(c + [""] * (3 - len(c)))
             + f" | {v['top'][0] if v['top'] else ''} |")
B += ["", "### How to read the numbers", "",
"- **Downloads ≠ users.** Hugging Face counts download requests for a repo (one per `config.json`/weights fetch). Repeated downloads, CI and mirrors all count.",
"- **The rows overlap.** GSQ-RCO, Ternary and many NVFP4/MXFP4 repos are also GGUF files; NVFP4 and FP8 repos are often stored as compressed-tensors. Don't add the rows up.",
"- **Two ways of counting.** GGUF, MLX, GPTQ, AWQ, bitsandbytes, compressed-tensors and Strata use the Hugging Face library/tag filter. All others search the repo *name* (e.g. `exl3`, `nvfp4`), so they miss repos that don't name the format and may include a few unrelated repos (e.g. `basalt`, `ternary`, `gsq`).",
"- **\"Made by\"** is who designed the format or method, not who uploads it. The engine lists come from the pages in [`formats/`](formats/) and are not complete.",
"- **BF16** has no count: almost every original model is BF16.",
"", "To refresh (≈2 minutes, no token needed):", "", "```bash",
"python3 scripts/hf_stats.py > data/hf-stats-$(date +%F).json && python3 scripts/make_stats_md.py",
"```"]

BEGIN, END = "<!-- stats:begin -->", "<!-- stats:end -->"
r = open("README.md").read()
r = r[:r.index(BEGIN)] + "\n".join([BEGIN, ""] + B + ["", END]) + r[r.index(END) + len(END):]

# sort the overview table (rows linking to formats/<page>.md) by downloads; rows without data go last
lines = r.split("\n")
i = next(n for n, x in enumerate(lines) if x.startswith("| Format | Bits"))
j = i + 2
while j < len(lines) and lines[j].startswith("|"):
    j += 1
def key(row):
    m = re.search(r"\(formats/([\w-]+)\.md\)", row)
    return -dl.get(m.group(1), -1) if m else 1
lines[i + 2:j] = sorted(lines[i + 2:j], key=key)
open("README.md", "w").write("\n".join(lines))
