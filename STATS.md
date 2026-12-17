# Hugging Face statistics per format

Counted on 2026-12-17 with [`scripts/hf_stats.py`](scripts/hf_stats.py); this page and the table in [README.md](README.md) are built by [`scripts/make_stats_md.py`](scripts/make_stats_md.py) (raw data: [`data/hf-stats-2026-12-17.json`](data/hf-stats-2026-12-17.json)).

## Downloads, makers and engines

Sorted by downloads in the last 30 days.

| Format | Made by | Engines that run it | Model repos | Downloads (30 days) | Downloads (all time) |
|---|---|---|---:|---:|---:|
| [GGUF](formats/gguf.md) | ggml / llama.cpp project | llama.cpp, Ollama, LM Studio, KoboldCpp, many apps | 236,446 | 738.3 M | 3.9 B |
| [MLX](formats/mlx.md) | Apple | mlx-lm, LM Studio, Ollama (MLX backend) | 33,354 | 56.9 M | 541.2 M |
| [GSQ-RCO](formats/gsq-rco.md) | IST Austria DASLab | llama.cpp and all GGUF engines | 505 | 34.8 M | 74.8 M |
| [NVFP4](formats/nvfp4.md) | NVIDIA | TensorRT-LLM, vLLM, SGLang, Tortoise | 5,945 | 34.2 M | 341.7 M |
| [FP8](formats/fp8.md) | NVIDIA / Arm / Intel (OCP standard) | vLLM, SGLang, TensorRT-LLM | 6,877 | 32.3 M | 517.5 M |
| [compressed-tensors](formats/compressed-tensors.md) | Neural Magic / Red Hat (llm-compressor) | vLLM, SGLang, Transformers | 12,203 | 26.5 M | 455.7 M |
| [Basalt / STQ](formats/basalt-stq.md) | jesdga (Basalt) | Basalt | 377 | 21.8 M | 25.5 M |
| [AWQ](formats/awq.md) | MIT Han Lab | vLLM, SGLang, Transformers, TensorRT-LLM | 8,612 | 15.3 M | 405.8 M |
| [Ternary](formats/ternary-bonsai.md) | PrismML (Bonsai) | PrismML llama.cpp fork; upstream llama.cpp (Q2_0 only) | 766 | 11.1 M | 32.4 M |
| [Strata](formats/strata.md) | Niko1221 (Strata app) | Strata | 291 | 8.5 M | 12.3 M |
| [GPTQ](formats/gptq.md) | research paper (IST Austria); GPTQModel | vLLM, SGLang, Transformers, ExLlama | 9,392 | 6.0 M | 153.4 M |
| [bitsandbytes (NF4/8-bit)](formats/bnb-nf4.md) | Tim Dettmers / bitsandbytes | Transformers, PEFT, Unsloth | 43,280 | 3.8 M | 158.4 M |
| [EXLR8](formats/exlr8.md) | Kindling AI | gr8 (DGX Spark) | 48 | 2.6 M | 4.8 M |
| [MXFP4](formats/mxfp4.md) | Open Compute Project (AMD, Arm, Intel, Meta, Microsoft, NVIDIA, Qualcomm) | vLLM, SGLang, llama.cpp, MLX | 2,060 | 1.3 M | 18.4 M |
| [EXL3](formats/exl3.md) | turboderp (ExLlamaV3) | ExLlamaV3, TabbyAPI | 3,150 | 403.5 k | 1.4 M |
| [INT8 W8A8](formats/int8-w8a8.md) | SmoothQuant (MIT); llm-compressor | vLLM, TensorRT-LLM | 1,421 | 131.0 k | 16.4 M |
| EXL2 | turboderp (ExLlamaV2) | ExLlamaV2, TabbyAPI | 9,119 | 111.0 k | 1.6 M |
| [FITQ](formats/fitq.md) | Morrowmake | TensorFold | 118 | 36.2 k | 36.3 k |

## Uploaders

| Format | Uploaders | Most downloaded repo |
|---|---:|---|
| GGUF | 42,181 | unsloth/Qwen4-35B-A3B-GGUF |
| MLX | 5,341 | mlx-community/parakeet-tdt-0.6b-v3 |
| GSQ-RCO | 266 | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
| NVFP4 | 1,938 | nvidia/Qwen3.6-35B-A3B-NVFP4 |
| FP8 | 2,510 | Qwen/Qwen3.8-27B-FP8 |
| compressed-tensors | 2,936 | unsloth/Qwen3.8-27B-NVFP4 |
| Basalt / STQ | 190 | jesdga/Qwen3.8-Flash-Next-Basalt |
| AWQ | 1,635 | Qwen/Qwen3-14B-AWQ |
| Ternary | 345 | prism-ml/Ternary-Bonsai-2-9B-gguf |
| Strata | 186 | strata-engine/Qwen4-35B-A3B-Strata |
| GPTQ | 1,943 | sfumato-ai/MiniMax-H3-INT4 |
| bitsandbytes (NF4/8-bit) | 8,858 | unsloth/mistral-7b-v0.3-bnb-4bit |
| EXLR8 | 8 | kindlingai/glm-5.3-exlr8-k2-k3-k4 |
| MXFP4 | 485 | soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF |
| EXL3 | 552 | malaiwah/GLM-5.2-EXL3-FQ-segments |
| INT8 W8A8 | 379 | RedHatAI/Mistral-Small-24B-Instruct-2501-quantized.w8a8 |
| EXL2 | 443 | icefog72/IceWhiskeyRP-7b-8bpw-exl2 |
| FITQ | 35 | IHaBiS/MiniMax-H3-FITQ |

## Top uploaders per format

Uploader = the Hugging Face account in front of the slash. Ranked by downloads in the last 30 days; in brackets: number of repos, downloads.

| Format | 1st | 2nd | 3rd |
|---|---|---|---|
| GGUF | unsloth (401, 129.0 M) | mradermacher (75,527, 81.9 M) | AtomicChat (143, 28.8 M) |
| MLX | lmstudio-community (333, 30.3 M) | mlx-community (5,693, 12.5 M) | ornith-ai (8, 2.7 M) |
| GSQ-RCO | ISTA-DASLab (14, 18.3 M) | ukisai (4, 5.4 M) | SC117 (4, 4.4 M) |
| NVFP4 | nvidia (98, 8.6 M) | unsloth (19, 5.0 M) | ornith-ai (4, 2.3 M) |
| FP8 | Qwen (41, 17.1 M) | RedHatAI (208, 2.8 M) | unsloth (104, 2.0 M) |
| compressed-tensors | cyankiwi (329, 5.1 M) | unsloth (52, 5.0 M) | RedHatAI (459, 4.7 M) |
| Basalt / STQ | jesdga (9, 14.6 M) | Shockem (7, 1.1 M) | florian862-art (9, 878.5 k) |
| AWQ | Qwen (40, 7.9 M) | QuantTrio (49, 1.5 M) | hugging-quants (5, 984.5 k) |
| Ternary | prism-ml (27, 10.2 M) | AtomicChat (7, 167.1 k) | OS-Software (5, 132.7 k) |
| Strata | strata-engine (5, 2.1 M) | Maximilian228 (7, 1.9 M) | SC117 (2, 893.6 k) |
| GPTQ | sfumato-ai (4, 2.3 M) | Maximilian228 (9, 1.0 M) | Qwen (74, 1.0 M) |
| bitsandbytes (NF4/8-bit) | unsloth (430, 2.9 M) | farbodtavakkoli (1, 171.0 k) | openbmb (6, 109.5 k) |
| EXLR8 | kindlingai (36, 2.6 M) | bertholomus (3, 58.6 k) | ZOFAR-LAB (1, 203) |
| MXFP4 | amd (63, 245.7 k) | mlx-community (122, 192.5 k) | soyaakinohara (1, 166.3 k) |
| EXL3 | Mia-AiLab (47, 56.3 k) | malaiwah (10, 47.5 k) | bertholomus (7, 33.6 k) |
| INT8 W8A8 | RedHatAI (91, 72.8 k) | JoaoZaokk (1, 6.5 k) | Avesed (4, 5.8 k) |
| EXL2 | LoneStriker (3,103, 48.4 k) | Zoyd (694, 8.5 k) | Dracones (300, 3.9 k) |
| FITQ | karwin7664 (30, 16.4 k) | aktor-lab (6, 7.6 k) | IHaBiS (5, 7.2 k) |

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
