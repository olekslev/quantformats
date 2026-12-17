# Hugging Face statistics per format

Counted on 2026-12-17 with [`scripts/hf_stats.py`](scripts/hf_stats.py) (raw data: [`data/hf-stats-2026-12-17.json`](data/hf-stats-2026-12-17.json)).

Sorted by downloads in the last 30 days.

| Format | Model repos | Downloads (30 days) | Downloads (all time) | Most downloaded repo |
|---|---:|---:|---:|---|
| GGUF | 236,445 | 738,322,336 | 3,852,571,856 | unsloth/Qwen4-35B-A3B-GGUF |
| MLX | 33,354 | 56,939,285 | 541,160,770 | mlx-community/parakeet-tdt-0.6b-v3 |
| GSQ-RCO | 505 | 34,801,348 | 74,820,514 | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
| NVFP4 | 5,945 | 34,230,707 | 341,690,213 | nvidia/Qwen3.6-35B-A3B-NVFP4 |
| FP8 | 6,877 | 32,348,603 | 517,488,451 | Qwen/Qwen3.8-27B-FP8 |
| compressed-tensors | 12,203 | 26,469,704 | 455,685,101 | unsloth/Qwen3.8-27B-NVFP4 |
| Basalt / STQ | 377 | 21,831,103 | 25,473,277 | jesdga/Qwen3.8-Flash-Next-Basalt |
| AWQ | 8,612 | 15,293,937 | 405,812,216 | Qwen/Qwen3-14B-AWQ |
| Ternary | 766 | 11,107,584 | 32,401,150 | prism-ml/Ternary-Bonsai-2-9B-gguf |
| Strata | 291 | 8,535,510 | 12,278,397 | strata-engine/Qwen4-35B-A3B-Strata |
| GPTQ | 9,392 | 6,015,154 | 153,378,993 | sfumato-ai/MiniMax-H3-INT4 |
| bitsandbytes (NF4/8-bit) | 43,280 | 3,798,323 | 158,381,955 | unsloth/mistral-7b-v0.3-bnb-4bit |
| EXLR8 | 48 | 2,634,945 | 4,775,449 | kindlingai/glm-5.3-exlr8-k2-k3-k4 |
| MXFP4 | 2,060 | 1,282,032 | 18,445,212 | soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF |
| EXL3 | 3,150 | 403,485 | 1,378,700 | malaiwah/GLM-5.2-EXL3-FQ-segments |
| INT8 W8A8 | 1,421 | 131,027 | 16,353,323 | RedHatAI/Mistral-Small-24B-Instruct-2501-quantized.w8a8 |
| EXL2 | 9,119 | 111,030 | 1,628,919 | icefog72/IceWhiskeyRP-7b-8bpw-exl2 |
| FITQ | 118 | 36,216 | 36,294 | IHaBiS/MiniMax-H3-FITQ |

## How to read this

- **Downloads ≠ users.** Hugging Face counts download requests for a repo (one per `config.json`/weights fetch). Repeated downloads, CI and mirrors all count.
- **The rows overlap.** GSQ-RCO, Ternary and many NVFP4/MXFP4 repos are also GGUF files; NVFP4 and FP8 repos are often stored as compressed-tensors. Don't add the rows up.
- **Two ways of counting.** GGUF, MLX, GPTQ, AWQ, bitsandbytes, compressed-tensors and Strata use the Hugging Face library/tag filter. All others search the repo *name* (e.g. `exl3`, `nvfp4`), so they miss repos that don't name the format and may include a few unrelated repos (e.g. `basalt`, `ternary`, `gsq`).
- **BF16** is left out: almost every original model is BF16, so there is no meaningful count.
- New formats (EXLR8, FITQ, Strata, GSQ-RCO) are only weeks old, so their all-time numbers are close to their 30-day numbers.

Run `python3 scripts/hf_stats.py > data/hf-stats-$(date +%F).json` to refresh (takes ~2 minutes, no token needed).
