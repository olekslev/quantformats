#!/usr/bin/env python3
"""Measure which quant types are used on Hugging Face for GGUF, MLX, EXL2 and EXL3.

GGUF: file names (*.gguf) in the most downloaded GGUF repos (sample, see GGUF_SAMPLE).
MLX / EXL2 / EXL3: all repo names of that format.
Output: JSON with, per format, how many repos use each type.
Usage: python3 scripts/hf_quant_types.py > data/hf-quant-types-$(date +%F).json
"""
import collections, json, re, sys, time, urllib.parse, urllib.request

API = "https://huggingface.co/api/models"
GGUF_SAMPLE = 2000  # top repos by downloads

def fetch(url):
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "quantformats-stats"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r), r.headers.get("Link", "")
        except Exception as e:
            print(f"  retry: {e}", file=sys.stderr); time.sleep(5 * (attempt + 1))
    raise RuntimeError(url)

def models(params, maxn=None):
    url = API + "?" + urllib.parse.urlencode(params + [("limit", "1000")])
    n = 0
    while url:
        data, link = fetch(url)
        for m in data:
            yield m; n += 1
            if maxn and n >= maxn: return
        mt = re.search(r'<([^>]+)>;\s*rel="next"', link)
        url = mt.group(1) if mt else None

GGUF_RE = re.compile(r"(?<![A-Za-z0-9])(I?Q\d_K_(?:XL|S|M|L)|I?Q\d_K|IQ\d_(?:XXS|XS|NL|S|M)|Q\d_\d|TQ\d_\d|PTQ\d_\d|PQ\d_\d|MXFP4|NVFP4|BF16|F16|F32|FP16)(?![A-Za-z0-9])", re.I)
def gguf_types():
    c = collections.Counter(); n = 0
    for m in models([("filter", "gguf"), ("sort", "downloads"), ("direction", "-1"), ("expand[]", "siblings")], GGUF_SAMPLE):
        n += 1
        types = set()
        for s in m.get("siblings", []):
            fn = s["rfilename"]
            if fn.lower().endswith(".gguf") and "mmproj" not in fn.lower():
                for t in GGUF_RE.findall(fn.replace("-", "_").split("/")[-1].replace("_", "-")
                                         .replace("-", "_")):
                    t = t.upper().replace("FP16", "F16")
                    types.add(t)
        c.update(types)
    return n, c

def name_types(params, rx, norm=lambda s: s):
    c = collections.Counter(); n = 0
    for m in models(params):
        n += 1
        c.update({norm(t) for t in rx.findall(m["id"].split("/")[-1])})
    return n, c

MLX_RE = re.compile(r"(?<![A-Za-z0-9])(\d)[-_]?bits?(?![A-Za-z0-9])|(?<![A-Za-z0-9])(mxfp4|nvfp4|mxfp8|dwq|bf16|fp16)(?![A-Za-z0-9])", re.I)
def mlx_types():
    c = collections.Counter(); n = 0
    for m in models([("filter", "mlx")]):
        n += 1
        found = set()
        for bits, other in MLX_RE.findall(m["id"].split("/")[-1]):
            found.add(f"{bits}-bit" if bits else other.upper().replace("DWQ", "DWQ (distilled)"))
        c.update(found)
    return n, c

BPW_RE = re.compile(r"(\d+(?:[._]\d+)?)\s*-?bpw", re.I)
def bpw(s):
    v = float(s.replace("_", "."))
    return f"{v:g} bpw"

out = {"date": time.strftime("%Y-%m-%d"), "gguf_sample": GGUF_SAMPLE, "formats": {}}
for name, fn in [("GGUF", gguf_types), ("MLX", mlx_types),
                 ("EXL2", lambda: name_types([("search", "exl2")], BPW_RE, bpw)),
                 ("EXL3", lambda: name_types([("search", "exl3")], BPW_RE, bpw))]:
    print(name, "...", file=sys.stderr)
    n, c = fn()
    out["formats"][name] = {"repos_checked": n, "types": dict(c.most_common())}
    print(f"  {n} repos, {len(c)} types", file=sys.stderr)
print(json.dumps(out, indent=1))
