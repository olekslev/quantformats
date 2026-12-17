# Quantization formats — short notes

One short page per format: what it is, how many bits, where it runs, what it is good for.

## Quick overview

| Format | Bits / weight | Type | Runs best on | Page |
|---|---|---|---|---|
| BF16 | 16 | baseline (no quantization) | everything | [bf16](formats/bf16.md) |
| FP8 | 8 | float | Ada, Hopper, Blackwell | [fp8](formats/fp8.md) |
| INT8 (W8A8) | 8 | integer | Ampere and newer | [int8-w8a8](formats/int8-w8a8.md) |
| NVFP4 | ~4.5 | float, blocks of 16 | Blackwell only | [nvfp4](formats/nvfp4.md) |
| MXFP4 / MXFP6 / MXFP8 | ~4.25 / 6.25 / 8.25 | float, blocks of 32 (open standard) | Blackwell, new AMD | [mxfp4](formats/mxfp4.md) |
| GPTQ | ~4.25 (2–8) | rounding method, INT4 | any NVIDIA GPU | [gptq](formats/gptq.md) |
| AWQ | ~4.25 | rounding method, INT4 | any NVIDIA GPU | [awq](formats/awq.md) |
| bitsandbytes NF4 | ~4.1–4.5 | 4-bit "normal float" | fine-tuning (QLoRA) | [bnb-nf4](formats/bnb-nf4.md) |
| GGUF (K / I-quants) | ~1.6–8.5 | file format + many quant types | CPU, every GPU, Apple | [gguf](formats/gguf.md) |
| GSQ-RCO | ~2.4–3.5 (mixed per tensor) | better rounding + type search → normal GGUF | everything llama.cpp runs on | [gsq-rco](formats/gsq-rco.md) |
| EXL3 | ~1–8 | trellis (QTIP) | NVIDIA consumer GPUs | [exl3](formats/exl3.md) |
| EXLR8 | ~2.25–4 (K2/K3/K4 mix) | trellis (EXL3) → FP8, MoE | DGX Spark, FP8 GPUs | [exlr8](formats/exlr8.md) |
| FITQ | 2–6 (+8) | trellis → INT8 | Ampere tested; others early | [fitq](formats/fitq.md) |
| Basalt / STQ-Trellis | 1.5–4 (STQ) | engine file + trellis | Blackwell, DGX Spark (Basalt only) | [basalt-stq](formats/basalt-stq.md) |
| Strata packs | ~2–6 (mixed per expert) | app file, experts offloaded | small NVIDIA GPUs, Macs (Strata only) | [strata](formats/strata.md) |
| Ternary (Bonsai 2) | ~1.8–2.3 | weights −1/0/+1, trained that way | CPU, CUDA, Metal (llama.cpp) | [ternary-bonsai](formats/ternary-bonsai.md) |
| MLX | 2–8 (4-bit ≈ 4.5) | integer, groups of 64 | Apple silicon only | [mlx](formats/mlx.md) |
| compressed-tensors | any | checkpoint layout (llm-compressor) | vLLM | [compressed-tensors](formats/compressed-tensors.md) |

How many models and downloads each format has on Hugging Face: [STATS.md](STATS.md).

## Three ideas to remember

1. **Scalar vs. trellis/codebook.** Scalar formats (FP8, INT8, NVFP4, MXFP4, GPTQ, AWQ, most GGUF) round each weight on its own: simple and fast. Trellis/codebook formats (EXL3, EXLR8, FITQ, STQ, GGUF I-quants) encode groups of weights together: better quality below 4 bits, more work to decode.
2. **Decode speed ≈ bytes read per token.** For one user, fewer bits per weight usually means faster answers. For prefill and many users, what counts is whether the GPU has native tensor cores for the format (e.g. FP4 on Blackwell).
3. **Format ≠ method ≠ file layout.** NVFP4 is a number format; GPTQ is a way to round into it; ModelOpt and compressed-tensors are two ways to store the same NVFP4 weights in files.
