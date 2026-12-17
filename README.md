# Quantization formats — short notes

One short page per format: what it is, how many bits, where it runs, what it is good for.

See also: [popularity, makers and engines](#popularity-makers-and-engines) · [full statistics](STATS.md)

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

## Popularity, makers and engines

<!-- stats:begin -->

Model repos and downloads on Hugging Face, counted on 2026-12-17. Sorted by downloads in the last 30 days. Rows overlap and downloads are not users; details, uploaders and caveats in [STATS.md](STATS.md).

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

<!-- stats:end -->

## Three ideas to remember

1. **Scalar vs. trellis/codebook.** Scalar formats (FP8, INT8, NVFP4, MXFP4, GPTQ, AWQ, most GGUF) round each weight on its own: simple and fast. Trellis/codebook formats (EXL3, EXLR8, FITQ, STQ, GGUF I-quants) encode groups of weights together: better quality below 4 bits, more work to decode.
2. **Decode speed ≈ bytes read per token.** For one user, fewer bits per weight usually means faster answers. For prefill and many users, what counts is whether the GPU has native tensor cores for the format (e.g. FP4 on Blackwell).
3. **Format ≠ method ≠ file layout.** NVFP4 is a number format; GPTQ is a way to round into it; ModelOpt and compressed-tensors are two ways to store the same NVFP4 weights in files.
