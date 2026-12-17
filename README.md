# Quantization formats — short notes

One short page per format: what it is, how many bits, where it runs, what it is good for.

See also: [popularity, makers, engines and uploaders](#popularity-makers-and-engines)

## Quick overview

| Format | Bits / weight | Type | Runs best on | Page |
|---|---|---|---|---|
| GGUF (K / I-quants) | ~1.6–8.5 | file format + many quant types | CPU, every GPU, Apple | [gguf](formats/gguf.md) |
| MLX | 2–8 (4-bit ≈ 4.5) | integer, groups of 64 | Apple silicon only | [mlx](formats/mlx.md) |
| GSQ-RCO | ~2.4–3.5 (mixed per tensor) | better rounding + type search → normal GGUF | everything llama.cpp runs on | [gsq-rco](formats/gsq-rco.md) |
| NVFP4 | ~4.5 | float, blocks of 16 | Blackwell only | [nvfp4](formats/nvfp4.md) |
| FP8 | 8 | float | Ada, Hopper, Blackwell | [fp8](formats/fp8.md) |
| compressed-tensors | any | checkpoint layout (llm-compressor) | vLLM | [compressed-tensors](formats/compressed-tensors.md) |
| Basalt / STQ-Trellis | 1.5–4 (STQ) | engine file + trellis | Blackwell, DGX Spark (Basalt only) | [basalt-stq](formats/basalt-stq.md) |
| AWQ | ~4.25 | rounding method, INT4 | any NVIDIA GPU | [awq](formats/awq.md) |
| Ternary (Bonsai 2) | ~1.8–2.3 | weights −1/0/+1, trained that way | CPU, CUDA, Metal (llama.cpp) | [ternary-bonsai](formats/ternary-bonsai.md) |
| Strata packs | ~2–6 (mixed per expert) | app file, experts offloaded | small NVIDIA GPUs, Macs (Strata only) | [strata](formats/strata.md) |
| GPTQ | ~4.25 (2–8) | rounding method, INT4 | any NVIDIA GPU | [gptq](formats/gptq.md) |
| bitsandbytes NF4 | ~4.1–4.5 | 4-bit "normal float" | fine-tuning (QLoRA) | [bnb-nf4](formats/bnb-nf4.md) |
| EXLR8 | ~2.25–4 (K2/K3/K4 mix) | trellis (EXL3) → FP8, MoE | DGX Spark, FP8 GPUs | [exlr8](formats/exlr8.md) |
| MXFP4 / MXFP6 / MXFP8 | ~4.25 / 6.25 / 8.25 | float, blocks of 32 (open standard) | Blackwell, new AMD | [mxfp4](formats/mxfp4.md) |
| EXL3 | ~1–8 | trellis (QTIP) | NVIDIA consumer GPUs | [exl3](formats/exl3.md) |
| INT8 (W8A8) | 8 | integer | Ampere and newer | [int8-w8a8](formats/int8-w8a8.md) |
| FITQ | 2–6 (+8) | trellis → INT8 | Ampere tested; others early | [fitq](formats/fitq.md) |
| BF16 | 16 | baseline (no quantization) | everything | [bf16](formats/bf16.md) |

## Popularity, makers and engines

<!-- stats:begin -->

Model repos and downloads on Hugging Face, counted on 2026-12-17 with [`scripts/hf_stats.py`](scripts/hf_stats.py) (raw data: [`data/hf-stats-2026-12-17.json`](data/hf-stats-2026-12-17.json)). Sorted by downloads in the last 30 days.

| Format | Made by | Engines that run it | Model repos | Downloads (30 days) | Downloads (all time) |
|---|---|---|---:|---:|---:|
| [GGUF](formats/gguf.md) | ggml / llama.cpp project | llama.cpp, Ollama, LM Studio, KoboldCpp, many apps | 236,446 | 738.3 M | 3.9 B |
| [MLX](formats/mlx.md) | Apple | mlx-lm, LM Studio, Ollama (MLX backend), TensorFold | 33,354 | 56.9 M | 541.2 M |
| [GSQ-RCO](formats/gsq-rco.md) | IST Austria DASLab | llama.cpp and all GGUF engines | 505 | 34.8 M | 74.8 M |
| [NVFP4](formats/nvfp4.md) | NVIDIA | TensorRT-LLM, vLLM, SGLang, TensorFold | 5,945 | 34.2 M | 341.7 M |
| [FP8](formats/fp8.md) | NVIDIA / Arm / Intel (OCP standard) | vLLM, SGLang, TensorRT-LLM, TensorFold | 6,877 | 32.3 M | 517.5 M |
| [compressed-tensors](formats/compressed-tensors.md) | Neural Magic / Red Hat (llm-compressor) | vLLM, SGLang, Transformers | 12,203 | 26.5 M | 455.7 M |
| [Basalt / STQ](formats/basalt-stq.md) | jesdga (Basalt) | Basalt | 377 | 21.8 M | 25.5 M |
| [AWQ](formats/awq.md) | MIT Han Lab | vLLM, SGLang, Transformers, TensorRT-LLM | 8,612 | 15.3 M | 405.8 M |
| [Ternary](formats/ternary-bonsai.md) | PrismML (Bonsai) | PrismML llama.cpp fork; upstream llama.cpp (Q2_0 only) | 766 | 11.1 M | 32.4 M |
| [Strata](formats/strata.md) | Niko1221 (Strata app) | Strata | 291 | 8.5 M | 12.3 M |
| [GPTQ](formats/gptq.md) | research paper (IST Austria); GPTQModel | vLLM, SGLang, Transformers, ExLlama | 9,392 | 6.0 M | 153.4 M |
| [bitsandbytes (NF4/8-bit)](formats/bnb-nf4.md) | Tim Dettmers / bitsandbytes | Transformers, PEFT, Unsloth | 43,280 | 3.8 M | 158.4 M |
| [EXLR8](formats/exlr8.md) | Kindling AI | gr8 (DGX Spark), TensorFold | 48 | 2.6 M | 4.8 M |
| [MXFP4](formats/mxfp4.md) | Open Compute Project (AMD, Arm, Intel, Meta, Microsoft, NVIDIA, Qualcomm) | vLLM, SGLang, llama.cpp, MLX, TensorFold | 2,060 | 1.3 M | 18.4 M |
| [EXL3](formats/exl3.md) | turboderp (ExLlamaV3) | ExLlamaV3, TabbyAPI, TensorFold | 3,150 | 403.5 k | 1.4 M |
| [INT8 W8A8](formats/int8-w8a8.md) | SmoothQuant (MIT); llm-compressor | vLLM, TensorRT-LLM | 1,421 | 131.0 k | 16.4 M |
| EXL2 | turboderp (ExLlamaV2) | ExLlamaV2, TabbyAPI | 9,119 | 111.0 k | 1.6 M |
| [FITQ](formats/fitq.md) | Morrowmake | TensorFold | 118 | 36.2 k | 36.3 k |

### Uploaders

Uploader = the Hugging Face account in front of the slash. Top 3 ranked by downloads in the last 30 days; in brackets: number of repos, downloads.

| Format | Uploaders | 1st | 2nd | 3rd | Most downloaded repo |
|---|---:|---|---|---|---|
| GGUF | 42,181 | unsloth (401, 129.0 M) | mradermacher (75,527, 81.9 M) | AtomicChat (143, 28.8 M) | unsloth/Qwen4-35B-A3B-GGUF |
| MLX | 5,341 | lmstudio-community (333, 30.3 M) | mlx-community (5,693, 12.5 M) | ornith-ai (8, 2.7 M) | mlx-community/parakeet-tdt-0.6b-v3 |
| GSQ-RCO | 266 | ISTA-DASLab (14, 18.3 M) | ukisai (4, 5.4 M) | SC117 (4, 4.4 M) | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
| NVFP4 | 1,938 | nvidia (98, 8.6 M) | unsloth (19, 5.0 M) | ornith-ai (4, 2.3 M) | nvidia/Qwen3.6-35B-A3B-NVFP4 |
| FP8 | 2,510 | Qwen (41, 17.1 M) | RedHatAI (208, 2.8 M) | unsloth (104, 2.0 M) | Qwen/Qwen3.8-27B-FP8 |
| compressed-tensors | 2,936 | cyankiwi (329, 5.1 M) | unsloth (52, 5.0 M) | RedHatAI (459, 4.7 M) | unsloth/Qwen3.8-27B-NVFP4 |
| Basalt / STQ | 190 | jesdga (9, 14.6 M) | Shockem (7, 1.1 M) | florian862-art (9, 878.5 k) | jesdga/Qwen3.8-Flash-Next-Basalt |
| AWQ | 1,635 | Qwen (40, 7.9 M) | QuantTrio (49, 1.5 M) | hugging-quants (5, 984.5 k) | Qwen/Qwen3-14B-AWQ |
| Ternary | 345 | prism-ml (27, 10.2 M) | AtomicChat (7, 167.1 k) | OS-Software (5, 132.7 k) | prism-ml/Ternary-Bonsai-2-9B-gguf |
| Strata | 186 | strata-engine (5, 2.1 M) | Maximilian228 (7, 1.9 M) | SC117 (2, 893.6 k) | strata-engine/Qwen4-35B-A3B-Strata |
| GPTQ | 1,943 | sfumato-ai (4, 2.3 M) | Maximilian228 (9, 1.0 M) | Qwen (74, 1.0 M) | sfumato-ai/MiniMax-H3-INT4 |
| bitsandbytes (NF4/8-bit) | 8,858 | unsloth (430, 2.9 M) | farbodtavakkoli (1, 171.0 k) | openbmb (6, 109.5 k) | unsloth/mistral-7b-v0.3-bnb-4bit |
| EXLR8 | 8 | kindlingai (36, 2.6 M) | bertholomus (3, 58.6 k) | ZOFAR-LAB (1, 203) | kindlingai/glm-5.3-exlr8-k2-k3-k4 |
| MXFP4 | 485 | amd (63, 245.7 k) | mlx-community (122, 192.5 k) | soyaakinohara (1, 166.3 k) | soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF |
| EXL3 | 552 | Mia-AiLab (47, 56.3 k) | malaiwah (10, 47.5 k) | bertholomus (7, 33.6 k) | malaiwah/GLM-5.2-EXL3-FQ-segments |
| INT8 W8A8 | 379 | RedHatAI (91, 72.8 k) | JoaoZaokk (1, 6.5 k) | Avesed (4, 5.8 k) | RedHatAI/Mistral-Small-24B-Instruct-2501-quantized.w8a8 |
| EXL2 | 443 | LoneStriker (3,103, 48.4 k) | Zoyd (694, 8.5 k) | Dracones (300, 3.9 k) | icefog72/IceWhiskeyRP-7b-8bpw-exl2 |
| FITQ | 35 | karwin7664 (30, 16.4 k) | aktor-lab (6, 7.6 k) | IHaBiS (5, 7.2 k) | IHaBiS/MiniMax-H3-FITQ |

### How to read the numbers

- **Downloads ≠ users.** Hugging Face counts download requests for a repo (one per `config.json`/weights fetch). Repeated downloads, CI and mirrors all count.
- **The rows overlap.** GSQ-RCO, Ternary and many NVFP4/MXFP4 repos are also GGUF files; NVFP4 and FP8 repos are often stored as compressed-tensors. Don't add the rows up.
- **Two ways of counting.** GGUF, MLX, GPTQ, AWQ, bitsandbytes, compressed-tensors and Strata use the Hugging Face library/tag filter. All others search the repo *name* (e.g. `exl3`, `nvfp4`), so they miss repos that don't name the format and may include a few unrelated repos (e.g. `basalt`, `ternary`, `gsq`).
- **"Made by"** is who designed the format or method, not who uploads it. The engine lists come from the pages in [`formats/`](formats/) and are not complete.
- **BF16** has no count: almost every original model is BF16.

To refresh (≈2 minutes, no token needed):

```bash
python3 scripts/hf_stats.py > data/hf-stats-$(date +%F).json && python3 scripts/make_stats_md.py
```

<!-- stats:end -->

## Three ideas to remember

1. **Scalar vs. trellis/codebook.** Scalar formats (FP8, INT8, NVFP4, MXFP4, GPTQ, AWQ, most GGUF) round each weight on its own: simple and fast. Trellis/codebook formats (EXL3, EXLR8, FITQ, STQ, GGUF I-quants) encode groups of weights together: better quality below 4 bits, more work to decode.
2. **Decode speed ≈ bytes read per token.** For one user, fewer bits per weight usually means faster answers. For prefill and many users, what counts is whether the GPU has native tensor cores for the format (e.g. FP4 on Blackwell).
3. **Format ≠ method ≠ file layout.** NVFP4 is a number format; GPTQ is a way to round into it; ModelOpt and compressed-tensors are two ways to store the same NVFP4 weights in files.
