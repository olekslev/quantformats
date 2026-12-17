#!/usr/bin/env python3
"""Build 4 X/Twitter slides (1600x900) from the newest data/hf-stats-*.json -> social/slides.html."""
import glob, json, html, os, sys
sys.path.insert(0, "scripts")
os.chdir(os.path.join(os.path.dirname(__file__), ".."))
import importlib.util
spec = importlib.util.spec_from_file_location("m", "scripts/make_stats_md.py")
src = open("scripts/make_stats_md.py").read()
INFO = {}; exec(src[src.index("INFO = {"):src.index("}\n", src.index("INFO = {")) + 2], {}, ns := {}); INFO = ns["INFO"]

f = sorted(glob.glob("data/hf-stats-*.json"))[-1]
d = json.load(open(f)); F = d["formats"]
rows = sorted(F.items(), key=lambda x: -x[1]["downloads_30d"])
NEW = {"GSQ-RCO", "Basalt / STQ", "Ternary", "Strata", "EXLR8", "FITQ"}
NAME = {"bitsandbytes (NF4/8-bit)": "bitsandbytes", "compressed-tensors": "compressed-tensors"}
def short(n):
    for div, u in ((1e9, " B"), (1e6, " M"), (1e3, " k")):
        if n >= div: return f"{n/div:.1f}{u}".replace(".0 ", " ")
    return str(int(n))
e = html.escape
date = d["date"]

def bars(items, value, cap=None, fmt=short):
    vmax = cap or max(value(v) for _, v in items)
    out = []
    for k, v in items:
        val = value(v); w = min(val, vmax) / vmax * 100
        cls = "new" if k in NEW else "old"
        brk = '<span class="brk"></span>' if cap and val > cap else ""
        out.append(f'<div class="row"><div class="lbl">{e(NAME.get(k,k))}</div><div class="track">'
                   f'<div class="bar {cls}" style="width:{w:.2f}%">{brk}</div><div class="val">{fmt(val)}</div></div></div>')
    return "\n".join(out)

legend = ('<div class="legend"><span><i class="sw old"></i>established format</span>'
          '<span><i class="sw new"></i>new format (late 2026)</span></div>')
foot = f'<div class="foot"><span>Source: Hugging Face API, counted {date} · downloads = download requests, not users</span><span>github.com/olekslev/quantformats</span></div>'

top12 = rows[:12]
gguf, mlx = F["GGUF"]["downloads_30d"], F["MLX"]["downloads_30d"]
per = sorted(F.items(), key=lambda x: -x[1]["downloads_30d"] / x[1]["repos"])[:10]

table = "\n".join(
    f'<tr><td class="f">{e(NAME.get(k,k))}</td><td>{e(INFO[k][0])}</td><td>{e(INFO[k][1])}</td>'
    f'<td class="n">{short(v["downloads_30d"])}</td></tr>' for k, v in rows[:8])

slides = f"""
<section class="s title">
 <div class="kicker">LLM quantization formats · Hugging Face · last 30 days</div>
 <h1>Which quant formats do people actually download?</h1>
 <div class="hero"><div class="big">{short(gguf)}</div>
  <div class="cap">GGUF downloads in 30 days:<br>about <b>{gguf/mlx:.0f}×</b> the next format<br>(MLX, {short(mlx)}). 18 formats compared.</div></div>
 {foot}
</section>

<section class="s">
 <h2>Downloads in the last 30 days</h2>
 <div class="sub">GGUF bar is cut off; its real value is shown. Rows overlap (e.g. GSQ-RCO files are also GGUF).</div>
 {legend}
 <div class="chart">{bars(top12, lambda v: v["downloads_30d"], cap=mlx * 1.15)}</div>
 {foot}
</section>

<section class="s">
 <h2>Who made each format, and what runs it</h2>
 <div class="sub">Top 8 by downloads in the last 30 days.</div>
 <table><thead><tr><th>Format</th><th>Made by</th><th>Engines that run it</th><th class="n">Downloads</th></tr></thead>
 <tbody>{table}</tbody></table>
 {foot}
</section>

<section class="s">
 <h2>New formats: few repos, many downloads each</h2>
 <div class="sub">Downloads per repo in the last 30 days. Driven by a few big MoE releases, often from one uploader.</div>
 {legend}
 <div class="chart">{bars(per, lambda v: v["downloads_30d"] / v["repos"])}</div>
 {foot}
</section>
"""

css = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:Inter,'Helvetica Neue',Arial,sans-serif;color:#efefef}
.s{width:1600px;height:900px;background:#191919;padding:72px 88px 0;position:relative;overflow:hidden;
   display:flex;flex-direction:column}
.kicker{color:#9c9c9c;font-size:28px;letter-spacing:.02em;margin-top:40px}
h1{font-size:84px;line-height:1.05;font-weight:800;margin-top:28px;max-width:1300px}
h2{font-size:56px;font-weight:800;line-height:1.1}
.sub{color:#9c9c9c;font-size:26px;margin-top:14px}
.hero{display:flex;align-items:flex-end;gap:48px;margin-top:80px}
.big{white-space:nowrap;font-size:170px;font-weight:800;line-height:.9;color:#338ced}
.cap{font-size:32px;line-height:1.4;color:#c9c9c9;padding-bottom:8px}
.cap b{color:#efefef}
.legend{display:flex;gap:36px;margin-top:22px;font-size:24px;color:#c9c9c9}
.sw{display:inline-block;width:18px;height:18px;border-radius:4px;margin-right:10px;vertical-align:-2px}
.chart{margin-top:22px;display:flex;flex-direction:column;gap:6px}
.row{display:flex;align-items:center;height:40px}
.lbl{width:300px;font-size:26px;color:#efefef;text-align:right;padding-right:22px;white-space:nowrap}
.track{flex:1;display:flex;align-items:center;gap:14px;max-width:1020px}
.bar{height:28px;border-radius:0 4px 4px 0;position:relative;min-width:3px}
.old{background:#338ced}.new{background:#e76624}
.brk{position:absolute;right:26px;top:-4px;width:12px;height:36px;background:#191919;transform:skewX(-20deg)}
.val{font-size:24px;color:#c9c9c9;white-space:nowrap;font-variant-numeric:tabular-nums}
table{margin-top:30px;border-collapse:collapse;font-size:24px;width:100%}
th{color:#9c9c9c;font-weight:600;text-align:left;padding:0 18px 12px 0;border-bottom:1px solid #3a3a3a}
td{padding:13px 18px 13px 0;border-bottom:1px solid #2a2a2a;color:#c9c9c9;vertical-align:top}
td.f{color:#efefef;font-weight:700;white-space:nowrap}
.n{text-align:right;font-variant-numeric:tabular-nums;color:#efefef;white-space:nowrap}
.foot{position:absolute;left:88px;right:88px;bottom:36px;display:flex;justify-content:space-between;
      font-size:20px;color:#7d7d7d}
"""
open("social/slides.html", "w").write(f"<!doctype html><meta charset=utf-8><style>{css}</style><body>{slides}</body>")
print("ok", f)
