#!/usr/bin/env python3
"""Write the statistics tables into README.md (between the stats markers) from the newest
data/hf-stats-*.json, and sort the README overview table by downloads."""
import glob, json, re

# format -> (who made the format, engines that run it); from the pages in formats/
INFO = {
    "GGUF": ("ggml / llama.cpp project", "llama.cpp, Ollama, LM Studio, KoboldCpp, many apps"),
    "MLX": ("Apple", "mlx-lm, LM Studio, TensorFold"),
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
    "AutoRound": ("Intel", "Transformers, vLLM, SGLang, llama.cpp (GGUF export)"),
    "ROCmFPX": ("HV3002 (llama.cpp fork)", "ROCmFPX fork, strix.cpp"),
    "Quark": ("AMD", "vLLM, SGLang (ROCm)"),
    "BitNet": ("Microsoft", "bitnet.cpp, llama.cpp, Transformers"),
    "HQQ": ("Mobius Labs", "Transformers, torchao / gemlite"),
    "AQLM": ("Yandex / IST Austria", "Transformers (aqlm)"),
    "QuIP#": ("Cornell RelaxML", "reference code"),
    "TFQ": ("TensorFold", "TensorFold"),
    "VPTQ": ("Microsoft", "Transformers (vptq)"),
}
RUNTIME_INFO = {
    "ONNX": ("Microsoft / Linux Foundation", "ONNX Runtime, Transformers.js", "everything"),
    "OpenVINO": ("Intel", "OpenVINO, Optimum Intel", "Intel CPUs, GPUs, NPUs"),
    "Core ML": ("Apple", "Core ML, WhisperKit", "iPhone, iPad, Mac"),
    "TFLite": ("Google", "TensorFlow Lite", "phones, edge"),
    "LiteRT-LM": ("Google", "LiteRT-LM", "Android, phones, edge"),
    "ExecuTorch": ("Meta (PyTorch)", "ExecuTorch", "phones, edge"),
    "CTranslate2": ("OpenNMT / Systran", "CTranslate2, faster-whisper", "CPU, NVIDIA"),
    "TensorRT": ("NVIDIA", "TensorRT, TensorRT-LLM", "NVIDIA"),
    "MLC LLM": ("MLC AI (CMU)", "MLC LLM, WebLLM", "phones, browsers (WebGPU), GPUs"),
    "Qualcomm QNN": ("Qualcomm", "QNN / ONNX Runtime QNN", "Snapdragon NPUs"),
    "RKLLM (Rockchip)": ("Rockchip", "RKLLM", "Rockchip NPUs (RK3588 …)"),
}

PAGES = {"GGUF": "gguf", "MLX": "mlx", "GPTQ": "gptq", "AWQ": "awq", "bitsandbytes (NF4/8-bit)": "bnb-nf4",
         "compressed-tensors": "compressed-tensors", "FP8": "fp8", "NVFP4": "nvfp4", "MXFP4": "mxfp4",
         "INT8 W8A8": "int8-w8a8", "EXL3": "exl3", "EXLR8": "exlr8", "FITQ": "fitq", "Basalt / STQ": "basalt-stq",
         "GSQ-RCO": "gsq-rco", "Ternary": "ternary-bonsai", "Strata": "strata",
         "AutoRound": "autoround", "ROCmFPX": "rocmfpx", "Quark": "quark", "BitNet": "bitnet", "HQQ": "hqq",
         "AQLM": "aqlm", "QuIP#": "quip-sharp", "TFQ": "tfq", "VPTQ": "vptq"}

# quant types per format that are not measured (from each format's docs / pages)
TYPES = {
    "GSQ-RCO": ["Q2_0", "IQ2_XS", "IQ3_XXS", "IQ3_S"],
    "NVFP4": ["NVFP4 (W4A4)", "NVFP4A16 (weights only)"],
    "FP8": ["FP8 E4M3 per-tensor", "FP8 per-channel (dynamic)", "FP8 block 128×128"],
    "compressed-tensors": ["W4A16", "W8A16", "W8A8 (INT8)", "W8A8 (FP8)", "FP8_DYNAMIC", "W4A8", "NVFP4", "NVFP4A16", "MXFP4"],
    "Basalt / STQ": ["STQ-Trellis 1.5–4 bpw (v8)", "NVFP4", "INT8", "GGUF types"],
    "AWQ": ["4-bit, group 128"],
    "Ternary": ["PTQ1_0", "PQ2_0", "Q2_0"],
    "Strata": ["Compact", "Balanced", "Ultra"],
    "GPTQ": ["2-bit", "3-bit", "4-bit", "8-bit (group size 32 / 64 / 128)"],
    "bitsandbytes (NF4/8-bit)": ["NF4", "FP4", "INT8 (LLM.int8)"],
    "EXLR8": ["K2", "K3", "K4", "manifests: home, down1, up1, bit225, bit243, bit260, bit325, bit338"],
    "MXFP4": ["MXFP4", "MXFP6", "MXFP8"],
    "INT8 W8A8": ["W8A8", "W8A16"],
    "FITQ": ["2", "2.5", "3", "3.5", "4", "5", "6", "8 bpw"],
    "AutoRound": ["2-bit", "3-bit", "4-bit", "8-bit", "mixed"],
    "ROCmFPX": ["Q4_0_ROCMFP4_FAST", "Q4_0_ROCMFP4_FAST_COHERENT", "Q6_0_ROCMFPX", "Q6_0_ROCMFPX_AGENT", "Q8_0_ROCMFPX", "Q8_0_ROCMFPX_AGENT"],
    "Quark": ["MXFP4", "MXFP6", "FP8", "INT8", "INT4 (W4A16 / W4A8)"],
    "BitNet": ["I2_S", "TL1", "TL2", "TQ1_0", "TQ2_0"],
    "HQQ": ["1–8 bit (4-bit and 2-bit most used)"],
    "AQLM": ["1x16", "2x8", "1x8 codebook layouts (~1–3 bit)"],
    "QuIP#": ["E8P 2-bit", "3-bit", "4-bit"],
    "TFQ": ["2.00", "2.50", "3.00", "3.55", "4.05", "4.60 bpw (per release)"],
    "VPTQ": ["~1–4 bit (vector length × codebook size, e.g. v8-k65536)"],
}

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

T = d.get("total", {})
B = [f"**{len(rows)} quant formats · {T.get('repos_unique', 0):,} model repos · {T.get('uploaders_unique', 0):,} uploaders · "
     f"{short(T.get('downloads_30d_unique', 0))} downloads in 30 days · {short(T.get('downloads_all_time_unique', 0))} all time** "
     "(each repo counted once).", "",
     f"Model repos and downloads on Hugging Face, counted on {d['date']} with "
     f"[`scripts/hf_stats.py`](scripts/hf_stats.py) (raw data: [`{f}`]({f})). "
     "Sorted by downloads in the last 30 days.", ""]
B += combined_table()
qf = sorted(glob.glob("data/hf-quant-types-*.json"))
Q = json.load(open(qf[-1]))["formats"] if qf else {}
if Q:
    Q["MLX"]["types"] = {k: v for k, v in Q["MLX"]["types"].items() if k not in ("9-bit",)}
B += ["", "### Quant types per format", "",
      "How many quant types (sizes / variants) each format has, most used first. For GGUF, MLX, EXL2 and EXL3 this is "
      f"measured on Hugging Face (raw data: [`{qf[-1] if qf else ''}`]({qf[-1] if qf else ''})): GGUF from the file names in the "
      f"{Q.get('GGUF', {}).get('repos_checked', 0):,} most downloaded GGUF repos, the others from all repo names; "
      "the number in brackets is how many repos use that type. For the other formats the list comes from their docs.", "",
      "| Format | Types | Most used types |", "|---|---:|---|"]
for k, v in rows:
    if k in Q:
        t = Q[k]["types"]
        top = ", ".join(f"{a} ({b:,})" for a, b in list(t.items())[:10])
        more = len(t) - 10
        B.append(f"| {k} | {len(t)} | {top}{f' … [+{more} more](#all-{k.lower()}-types)' if more > 0 else ''} |")
    elif k in TYPES:
        B.append(f"| {k} | {len(TYPES[k])} | {', '.join(TYPES[k])} |")
B += ["", "GGUF file names also carry uploader-specific variants (e.g. Unsloth `_XL`, bartowski `_L`: same type, "
      "bigger embedding/output layers), so its count is higher than the ~30 types llama.cpp defines.", ""]
for k in ("GGUF", "MLX", "EXL2", "EXL3"):
    if k in Q:
        t = Q[k]["types"]
        B += [f'<details id="all-{k.lower()}-types"><summary>All {len(t)} {k} types (repos using each)</summary>', "",
              ", ".join(f"{a} ({b:,})" for a, b in t.items()), "", "</details>", ""]
B += ["", "### Uploaders", "",
      "Uploader = the Hugging Face account in front of the slash. Top 3 ranked by downloads in the last 30 days; "
      "in brackets: number of repos, downloads.", "",
      "| Format | Uploaders | 1st | 2nd | 3rd | Most downloaded repo |", "|---|---:|---|---|---|---|"]
for k, v in rows:
    c = [f"{x['author']} ({x['repos']:,}, {short(x['downloads_30d'])})" for x in v["top_creators"][:3]]
    B.append(f"| {k} | {v['authors_total']:,} | " + " | ".join(c + [""] * (3 - len(c)))
             + f" | {v['top'][0] if v['top'] else ''} |")
RT = d.get("runtime", {})
if RT:
    B += ["", "### Runtime formats (not counted above)", "",
          "Files made for one runtime or device. Many of these models are quantized (INT4/INT8 …), many are not, "
          "so they are not in the totals or the tables above.", "",
          "| Runtime format | Made by | Runs in | Runs on | Model repos | Downloads (30 days) |", "|---|---|---|---|---:|---:|"]
    for k, v in sorted(RT.items(), key=lambda x: -x[1]["downloads_30d"]):
        a, r, h = RUNTIME_INFO.get(k, ("", "", ""))
        B.append(f"| {k} | {a} | {r} | {h} | {v['repos']:,} | {short(v['downloads_30d'])} |")
B += ["", "### How to read the numbers", "",
"- **Downloads ≠ users.** Hugging Face counts download requests for a repo (one per `config.json`/weights fetch). Repeated downloads, CI and mirrors all count.",
"- **The rows overlap.** GSQ-RCO, Ternary and many NVFP4/MXFP4 repos are also GGUF files; NVFP4 and FP8 repos are often stored as compressed-tensors. Don't add the rows up.",
"- **Two ways of counting.** GGUF, MLX, GPTQ, AWQ, bitsandbytes, compressed-tensors, AutoRound, HQQ, AQLM and VPTQ use the Hugging Face library/tag filter. All others search the repo *name* (e.g. `exl3`, `nvfp4`) and keep only names that match a stricter pattern (so `fitq` does not count `FitQuest`). They miss repos that don't name the format, and a few unrelated repos can remain.",
"- **\"New\"** (orange on the slides) means the format's first repo on Hugging Face is from 2026.",
"- **\"Made by\"** is who designed the format or method, not who uploads it. The engine lists come from the pages in [`formats/`](formats/) and are not complete.",
"- **BF16** has no count: almost every original model is BF16.",
"", "To refresh (≈5 minutes, no token needed):", "", "```bash",
"python3 scripts/hf_stats.py > data/hf-stats-$(date +%F).json && python3 scripts/hf_quant_types.py > data/hf-quant-types-$(date +%F).json && python3 scripts/make_stats_md.py",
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
