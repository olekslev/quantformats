#!/usr/bin/env python3
"""Count Hugging Face model repos and downloads per quantization format.

Uses the public Hugging Face API (no token needed). For each format it runs one
query (a library/tag filter or a name search), pages through all results and sums
`downloads` (last 30 days) and `downloadsAllTime`, and ranks uploaders
(the part of the repo id before the slash) by downloads.
Usage: python3 scripts/hf_stats.py > stats.json
"""
import json, re, sys, time, urllib.request, urllib.parse

API = "https://huggingface.co/api/models"
# format -> (kind, value[, exclude regex]); kind "filter" = HF tag/library, "search" = text in repo name
QUERIES = {
    "GGUF": ("filter", "gguf"),
    "MLX": ("filter", "mlx"),
    "GPTQ": ("filter", "gptq"),
    "AWQ": ("filter", "awq"),
    "bitsandbytes (NF4/8-bit)": ("filter", "bitsandbytes"),
    "compressed-tensors": ("filter", "compressed-tensors"),
    "FP8": ("search", "fp8"),
    "NVFP4": ("search", "nvfp4"),
    "MXFP4": ("search", "mxfp4"),
    "INT8 W8A8": ("search", "w8a8"),
    "EXL2": ("search", "exl2"),
    "EXL3": ("search", "exl3"),
    "EXLR8": ("search", "exlr8"),
    "FITQ": ("search", "fitq"),
    "Basalt / STQ": ("search", "basalt"),
    "GSQ-RCO": ("search", "gsq"),
    "Ternary": ("search", "ternary"),
    "Strata": ("filter", "strata"),
    "AutoRound": ("filter", "auto-round"),
    "ROCmFPX": ("search", "rocmfpx"),
    "Quark": ("search", "quark"),
    "BitNet": ("search", "bitnet", r"tiny-random"),
    "HQQ": ("filter", "hqq"),
    "AQLM": ("filter", "aqlm"),
    "QuIP#": ("search", "quip", r"quipu"),
    "TFQ": ("search", "tfq"),
    "VPTQ": ("filter", "vptq"),
}
# runtime / export formats: models for one runtime or device, often but not always quantized.
# Counted separately and NOT included in the totals.
RUNTIME = {
    "ONNX": ("filter", "onnx"),
    "OpenVINO": ("filter", "openvino"),
    "Core ML": ("filter", "coreml"),
    "TFLite": ("filter", "tflite"),
    "LiteRT-LM": ("filter", "litert-lm"),
    "ExecuTorch": ("filter", "executorch"),
    "CTranslate2": ("filter", "ctranslate2"),
    "TensorRT": ("filter", "tensorrt"),
    "MLC LLM": ("filter", "mlc-llm"),
    "Qualcomm QNN": ("search", "qnn"),
    "RKLLM (Rockchip)": ("search", "rkllm"),
}

def fetch(url):
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "quantformats-stats"})
            with urllib.request.urlopen(req, timeout=60) as r:
                link = r.headers.get("Link", "")
                return json.load(r), link
        except Exception as e:
            wait = 5 * (attempt + 1)
            print(f"  retry in {wait}s: {e}", file=sys.stderr)
            time.sleep(wait)
    raise RuntimeError(url)

SEEN = {}  # repo id -> (downloads_30d, downloads_all_time): de-duplicated across formats

def count(kind, value, exclude=None, track=True):
    params = [(kind, value), ("limit", "1000"),
              ("expand[]", "downloads"), ("expand[]", "downloadsAllTime")]
    url = API + "?" + urllib.parse.urlencode(params)
    repos = dl30 = dlall = 0
    top = []
    authors = {}  # author -> [repos, downloads_30d]
    while url:
        data, link = fetch(url)
        for m in data:
            if exclude and re.search(exclude, m["id"], re.I):
                continue
            repos += 1
            d = m.get("downloads") or 0
            dl30 += d
            dlall += m.get("downloadsAllTime") or 0
            top.append((d, m["id"]))
            if track:
                SEEN[m["id"]] = (d, m.get("downloadsAllTime") or 0)
            a = authors.setdefault(m["id"].split("/")[0], [0, 0])
            a[0] += 1
            a[1] += d
        top = sorted(top, reverse=True)[:3]
        mt = re.search(r'<([^>]+)>;\s*rel="next"', link)
        url = mt.group(1) if mt else None
    return {"repos": repos, "downloads_30d": dl30, "downloads_all_time": dlall,
            "top": [i for _, i in top],
            "authors_total": len(authors),
            "top_creators": [{"author": k, "repos": v[0], "downloads_30d": v[1]}
                             for k, v in sorted(authors.items(), key=lambda x: -x[1][1])[:5]]}

out = {}
for name, q in QUERIES.items():
    print(f"{name} ...", file=sys.stderr)
    out[name] = count(*q)
    print(f"  {out[name]['repos']} repos", file=sys.stderr)
runtime = {}
for name, q in RUNTIME.items():
    print(f"{name} (runtime) ...", file=sys.stderr)
    runtime[name] = count(*q, track=False)
total = {"repos_unique": len(SEEN),
         "downloads_30d_unique": sum(a for a, _ in SEEN.values()),
         "downloads_all_time_unique": sum(b for _, b in SEEN.values()),
         "uploaders_unique": len({i.split("/")[0] for i in SEEN})}
print(json.dumps({"date": time.strftime("%Y-%m-%d"), "total": total, "formats": out, "runtime": runtime}, indent=1))
