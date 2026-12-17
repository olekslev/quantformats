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
| AutoRound | 2–8 (4-bit most used) | rounding method, exports GPTQ/AWQ/GGUF | NVIDIA, Intel, AMD | [autoround](formats/autoround.md) |
| EXL3 | ~1–8 | trellis (QTIP) | NVIDIA consumer GPUs | [exl3](formats/exl3.md) |
| ROCmFPX | 4 / 6 / 8 | GGUF types for AMD (llama.cpp fork) | AMD GPUs, Strix Halo | [rocmfpx](formats/rocmfpx.md) |
| Quark | ~4.25 (MXFP4) – 8 | AMD toolkit: MXFP4/6, FP8, INT4/8 | AMD Instinct | [quark](formats/quark.md) |
| BitNet b1.58 | ~1.58 | weights −1/0/+1, trained that way | CPUs, edge | [bitnet](formats/bitnet.md) |
| INT8 (W8A8) | 8 | integer | Ampere and newer | [int8-w8a8](formats/int8-w8a8.md) |
| HQQ | 1–8 | rounding without calibration data | NVIDIA, CPU | [hqq](formats/hqq.md) |
| FITQ | 2–6 (+8) | trellis → INT8 | Ampere tested; others early | [fitq](formats/fitq.md) |
| TFQ | ~2–4.6 (mixed per expert) | integer-only decode, mixed per expert (MoE) | Mac, NVIDIA, AMD (TensorFold only) | [tfq](formats/tfq.md) |
| AQLM | ~1–3 | additive codebooks | NVIDIA | [aqlm](formats/aqlm.md) |
| QuIP# | 2–4 | Hadamard + E8 lattice codebook | NVIDIA (research) | [quip-sharp](formats/quip-sharp.md) |
| VPTQ | ~1–4 | vector codebooks | NVIDIA (research) | [vptq](formats/vptq.md) |
| BF16 | 16 | baseline (no quantization) | everything | [bf16](formats/bf16.md) |

## Popularity, makers and engines

<!-- stats:begin -->

**27 quant formats · 363,033 model repos · 58,937 uploaders · 909.4 M downloads in 30 days · 6.2 B all time** (each repo counted once).

Model repos and downloads on Hugging Face, counted on 2026-12-17 with [`scripts/hf_stats.py`](scripts/hf_stats.py) (raw data: [`data/hf-stats-2026-12-17.json`](data/hf-stats-2026-12-17.json)). Sorted by downloads in the last 30 days.

| Format | Made by | Engines that run it | Model repos | Downloads (30 days) | Downloads (all time) |
|---|---|---|---:|---:|---:|
| [GGUF](formats/gguf.md) | ggml / llama.cpp project | llama.cpp, Ollama, LM Studio, KoboldCpp, many apps | 236,514 | 739.1 M | 3.9 B |
| [MLX](formats/mlx.md) | Apple | mlx-lm, LM Studio, TensorFold | 33,362 | 56.9 M | 541.2 M |
| [GSQ-RCO](formats/gsq-rco.md) | IST Austria DASLab | llama.cpp and all GGUF engines | 414 | 34.7 M | 74.5 M |
| [NVFP4](formats/nvfp4.md) | NVIDIA | TensorRT-LLM, vLLM, SGLang, TensorFold | 5,946 | 34.2 M | 341.7 M |
| [FP8](formats/fp8.md) | NVIDIA / Arm / Intel (OCP standard) | vLLM, SGLang, TensorRT-LLM, TensorFold | 6,877 | 32.4 M | 517.5 M |
| [compressed-tensors](formats/compressed-tensors.md) | Neural Magic / Red Hat (llm-compressor) | vLLM, SGLang, Transformers | 12,208 | 26.5 M | 455.7 M |
| [Basalt / STQ](formats/basalt-stq.md) | jesdga (Basalt) | Basalt | 359 | 21.8 M | 25.5 M |
| [AWQ](formats/awq.md) | MIT Han Lab | vLLM, SGLang, Transformers, TensorRT-LLM | 8,612 | 15.3 M | 406.0 M |
| [Ternary](formats/ternary-bonsai.md) | PrismML (Bonsai) | PrismML llama.cpp fork; upstream llama.cpp (Q2_0 only) | 696 | 11.1 M | 32.4 M |
| [Strata](formats/strata.md) | Niko1221 (Strata app) | Strata | 143 | 6.2 M | 8.9 M |
| [GPTQ](formats/gptq.md) | research paper (IST Austria); GPTQModel | vLLM, SGLang, Transformers, ExLlama | 9,393 | 6.0 M | 153.4 M |
| [bitsandbytes (NF4/8-bit)](formats/bnb-nf4.md) | Tim Dettmers / bitsandbytes | Transformers, PEFT, Unsloth | 43,282 | 3.8 M | 158.4 M |
| [EXLR8](formats/exlr8.md) | Kindling AI | gr8 (DGX Spark), TensorFold | 48 | 2.6 M | 4.8 M |
| [MXFP4](formats/mxfp4.md) | Open Compute Project (AMD, Arm, Intel, Meta, Microsoft, NVIDIA, Qualcomm) | vLLM, SGLang, llama.cpp, MLX, TensorFold | 2,062 | 1.3 M | 18.4 M |
| [AutoRound](formats/autoround.md) | Intel | Transformers, vLLM, SGLang, llama.cpp (GGUF export) | 1,997 | 1.1 M | 18.3 M |
| [EXL3](formats/exl3.md) | turboderp (ExLlamaV3) | ExLlamaV3, TabbyAPI, TensorFold | 3,155 | 403.5 k | 1.4 M |
| [ROCmFPX](formats/rocmfpx.md) | HV3002 (llama.cpp fork) | ROCmFPX fork, strix.cpp | 164 | 276.4 k | 634.7 k |
| [Quark](formats/quark.md) | AMD | vLLM, SGLang (ROCm) | 152 | 173.5 k | 1.7 M |
| [BitNet](formats/bitnet.md) | Microsoft | bitnet.cpp, llama.cpp, Transformers | 463 | 162.5 k | 2.0 M |
| [INT8 W8A8](formats/int8-w8a8.md) | SmoothQuant (MIT); llm-compressor | vLLM, TensorRT-LLM | 1,421 | 130.6 k | 16.4 M |
| EXL2 | turboderp (ExLlamaV2) | ExLlamaV2, TabbyAPI | 9,112 | 110.8 k | 1.6 M |
| [HQQ](formats/hqq.md) | Mobius Labs | Transformers, torchao / gemlite | 309 | 105.7 k | 817.7 k |
| [FITQ](formats/fitq.md) | Morrowmake | TensorFold | 107 | 36.0 k | 36.0 k |
| [TFQ](formats/tfq.md) | TensorFold | TensorFold | 39 | 7.7 k | 7.7 k |
| [AQLM](formats/aqlm.md) | Yandex / IST Austria | Transformers (aqlm) | 150 | 5.6 k | 346.9 k |
| [QuIP#](formats/quip-sharp.md) | Cornell RelaxML | reference code | 77 | 1.1 k | 484.1 k |
| [VPTQ](formats/vptq.md) | Microsoft | Transformers (vptq) | 96 | 1.1 k | 32.8 k |

### Quant types per format

How many quant types (sizes / variants) each format has, most used first. For GGUF, MLX, EXL2 and EXL3 this is measured on Hugging Face (raw data: [`data/hf-quant-types-2026-12-17.json`](data/hf-quant-types-2026-12-17.json)): GGUF from the file names in the 2,000 most downloaded GGUF repos, the others from all repo names; the number in brackets is how many repos use that type. For the other formats the list comes from their docs.

| Format | Types | Most used types |
|---|---:|---|
| GGUF | 67 | Q4_K_M (1,415), Q8_0 (1,412), Q6_K (1,228), Q5_K_M (1,143), Q3_K_M (938), Q4_K_S (879), IQ4_XS (875), Q2_K (847), Q5_K_S (830), Q3_K_S (755) … [+57 more](#all-gguf-types) |
| MLX | 14 | 4-bit (6,545), 8-bit (4,348), 6-bit (1,936), BF16 (1,622), FP16 (1,518), 5-bit (756), MXFP4 (730), 3-bit (712), 2-bit (554), MXFP8 (478) … [+4 more](#all-mlx-types) |
| GSQ-RCO | 4 | Q2_0, IQ2_XS, IQ3_XXS, IQ3_S |
| NVFP4 | 2 | NVFP4 (W4A4), NVFP4A16 (weights only) |
| FP8 | 3 | FP8 E4M3 per-tensor, FP8 per-channel (dynamic), FP8 block 128×128 |
| compressed-tensors | 9 | W4A16, W8A16, W8A8 (INT8), W8A8 (FP8), FP8_DYNAMIC, W4A8, NVFP4, NVFP4A16, MXFP4 |
| Basalt / STQ | 4 | STQ-Trellis 1.5–4 bpw (v8), NVFP4, INT8, GGUF types |
| AWQ | 1 | 4-bit, group 128 |
| Ternary | 3 | PTQ1_0, PQ2_0, Q2_0 |
| Strata | 3 | Compact, Balanced, Ultra |
| GPTQ | 4 | 2-bit, 3-bit, 4-bit, 8-bit (group size 32 / 64 / 128) |
| bitsandbytes (NF4/8-bit) | 3 | NF4, FP4, INT8 (LLM.int8) |
| EXLR8 | 4 | K2, K3, K4, manifests: home, down1, up1, bit225, bit243, bit260, bit325, bit338 |
| MXFP4 | 3 | MXFP4, MXFP6, MXFP8 |
| AutoRound | 5 | 2-bit, 3-bit, 4-bit, 8-bit, mixed |
| EXL3 | 194 | 4 bpw (417), 6 bpw (207), 3 bpw (190), 8 bpw (147), 5 bpw (132), 4.5 bpw (100), 3.5 bpw (97), 2.5 bpw (58), 2 bpw (42), 2.9 bpw (37) … [+184 more](#all-exl3-types) |
| ROCmFPX | 6 | Q4_0_ROCMFP4_FAST, Q4_0_ROCMFP4_FAST_COHERENT, Q6_0_ROCMFPX, Q6_0_ROCMFPX_AGENT, Q8_0_ROCMFPX, Q8_0_ROCMFPX_AGENT |
| Quark | 5 | MXFP4, MXFP6, FP8, INT8, INT4 (W4A16 / W4A8) |
| BitNet | 5 | I2_S, TL1, TL2, TQ1_0, TQ2_0 |
| INT8 W8A8 | 2 | W8A8, W8A16 |
| EXL2 | 114 | 4 bpw (1,149), 8 bpw (1,101), 6 bpw (1,055), 5 bpw (923), 3 bpw (779), 3.5 bpw (309), 6.5 bpw (248), 4.5 bpw (214), 4.65 bpw (212), 2.4 bpw (177) … [+104 more](#all-exl2-types) |
| HQQ | 1 | 1–8 bit (4-bit and 2-bit most used) |
| FITQ | 8 | 2, 2.5, 3, 3.5, 4, 5, 6, 8 bpw |
| TFQ | 6 | 2.00, 2.50, 3.00, 3.55, 4.05, 4.60 bpw (per release) |
| AQLM | 3 | 1x16, 2x8, 1x8 codebook layouts (~1–3 bit) |
| QuIP# | 3 | E8P 2-bit, 3-bit, 4-bit |
| VPTQ | 1 | ~1–4 bit (vector length × codebook size, e.g. v8-k65536) |

GGUF file names also carry uploader-specific variants (e.g. Unsloth `_XL`, bartowski `_L`: same type, bigger embedding/output layers), so its count is higher than the ~30 types llama.cpp defines.

<details id="all-gguf-types"><summary>All 67 GGUF types (repos using each)</summary>

Q4_K_M (1,415), Q8_0 (1,412), Q6_K (1,228), Q5_K_M (1,143), Q3_K_M (938), Q4_K_S (879), IQ4_XS (875), Q2_K (847), Q5_K_S (830), Q3_K_S (755), Q4_0 (700), BF16 (668), Q3_K_L (633), IQ3_XXS (617), IQ2_M (586), IQ2_XXS (499), Q4_1 (487), IQ3_M (470), F16 (460), IQ4_NL (441), IQ1_M (422), IQ2_XS (411), IQ2_S (393), IQ3_XS (393), IQ1_S (364), Q3_K_XL (358), IQ3_S (342), Q2_K_L (249), Q4_K_XL (247), Q2_K_XL (222), Q5_K_XL (194), Q6_K_XL (190), Q8_K_XL (183), Q4_K_L (180), Q5_0 (173), Q6_K_L (167), Q2_K_S (160), Q5_K_L (137), Q4_K (123), Q5_1 (116), F32 (89), Q5_K (81), MXFP4 (76), Q3_K (59), Q6_K_S (43), NVFP4 (39), TQ1_0 (38), Q2_0 (21), PQ2_0 (21), Q6_K_M (20), PTQ1_0 (20), Q8_K (15), Q8_K_L (13), Q2_K_M (12), TQ2_0 (12), Q1_0 (11), IQ3_K (4), TQ2_1 (3), TQ3_0 (3), Q2_2 (2), Q2_1 (2), IQ5_K (2), IQ4_K (2), IQ1_XS (2), IQ1_XXS (2), IQ4_XXS (1), Q6_0 (1)

</details>

<details id="all-mlx-types"><summary>All 14 MLX types (repos using each)</summary>

4-bit (6,545), 8-bit (4,348), 6-bit (1,936), BF16 (1,622), FP16 (1,518), 5-bit (756), MXFP4 (730), 3-bit (712), 2-bit (554), MXFP8 (478), NVFP4 (295), DWQ (distilled) (157), 1-bit (23), 7-bit (10)

</details>

<details id="all-exl2-types"><summary>All 114 EXL2 types (repos using each)</summary>

4 bpw (1,149), 8 bpw (1,101), 6 bpw (1,055), 5 bpw (923), 3 bpw (779), 3.5 bpw (309), 6.5 bpw (248), 4.5 bpw (214), 4.65 bpw (212), 2.4 bpw (177), 2.5 bpw (137), 3.75 bpw (132), 4.25 bpw (123), 7 bpw (94), 5.5 bpw (80), 2.2 bpw (73), 2.65 bpw (51), 2 bpw (49), 2.25 bpw (44), 1 bpw (42), 2.8 bpw (32), 2.75 bpw (26), 2.6 bpw (25), 4.2 bpw (25), 7.5 bpw (19), 2.3 bpw (15), 2.55 bpw (14), 3.7 bpw (13), 2.7 bpw (11), 2.85 bpw (11), 3.25 bpw (11), 3.2 bpw (10), 4.6 bpw (8), 6.9 bpw (8), 6.3 bpw (7), 4.125 bpw (6), 7.1 bpw (6), 4.7 bpw (6), 4.85 bpw (5), 3.8 bpw (5), 0.2 bpw (5), 8.1 bpw (5), 4.75 bpw (5), 8.05 bpw (5), 2.18 bpw (4), 5.6 bpw (4), 2.9 bpw (4), 6.4 bpw (4), 4.8 bpw (4), 4.3 bpw (4), 4.86 bpw (4), 1.5 bpw (4), 4.1 bpw (3), 2.64 bpw (3), 31 bpw (3), 3.1 bpw (3), 50 bpw (3), 2.24 bpw (3), 4.4 bpw (3), 4.55 bpw (3), 8.04 bpw (3), 5.3 bpw (3), 3.65 bpw (3), 425 bpw (3), 5.25 bpw (2), 6.125 bpw (2), 5.15 bpw (2), 5.8 bpw (2), 65 bpw (2), 3.35 bpw (2), 6.85 bpw (2), 4.15 bpw (2), 2.05 bpw (2), 5.75 bpw (2), 6.8 bpw (2), 4.48 bpw (2), 6.05 bpw (1), 5.125 bpw (1), 5.4 bpw (1), 5.53 bpw (1), 2.37 bpw (1), 2.68 bpw (1), 4.63 bpw (1), 2.67 bpw (1), 465 bpw (1), 445 bpw (1), 80 bpw (1), 4.9 bpw (1), 40 bpw (1), 267 bpw (1), 2.21 bpw (1), 3.9 bpw (1), 3.85 bpw (1), 6.95 bpw (1), 3.92 bpw (1), 4.35 bpw (1), 0.1 bpw (1), 5.9 bpw (1), 6.33 bpw (1), 5.32 bpw (1), 4.32 bpw (1), 3.17 bpw (1), 8.08 bpw (1), 0 bpw (1), 0.9 bpw (1), 4.47 bpw (1), 3.53 bpw (1), 2.86 bpw (1), 6.75 bpw (1), 8.5 bpw (1), 3.6 bpw (1), 0.5 bpw (1), 7.75 bpw (1), 2.15 bpw (1)

</details>

<details id="all-exl3-types"><summary>All 194 EXL3 types (repos using each)</summary>

4 bpw (417), 6 bpw (207), 3 bpw (190), 8 bpw (147), 5 bpw (132), 4.5 bpw (100), 3.5 bpw (97), 2.5 bpw (58), 2 bpw (42), 2.9 bpw (37), 4.25 bpw (25), 6.5 bpw (22), 3.05 bpw (20), 2.75 bpw (18), 3.25 bpw (16), 2.25 bpw (15), 4.05 bpw (15), 2.8 bpw (12), 5.5 bpw (12), 2.1 bpw (10), 4.15 bpw (10), 3.08 bpw (9), 7 bpw (9), 3.4 bpw (8), 2.65 bpw (8), 3.42 bpw (8), 2.7 bpw (7), 3.1 bpw (7), 3.85 bpw (7), 5.05 bpw (6), 4.22 bpw (6), 3.2 bpw (6), 4.08 bpw (6), 2.05 bpw (6), 4.17 bpw (5), 3.65 bpw (5), 3.75 bpw (5), 3.3 bpw (5), 2.2 bpw (5), 3.18 bpw (5), 6.05 bpw (5), 3.07 bpw (4), 3.45 bpw (4), 2.4 bpw (4), 4.65 bpw (4), 1.8 bpw (4), 3.14 bpw (4), 4.09 bpw (4), 3.68 bpw (4), 3.55 bpw (4), 6.08 bpw (4), 3.03 bpw (4), 3.17 bpw (3), 3.6 bpw (3), 1.4 bpw (3), 1.5 bpw (3), 2.15 bpw (3), 2.08 bpw (3), 3.54 bpw (3), 3.7 bpw (3), 4.1 bpw (3), 3.51 bpw (3), 2.52 bpw (3), 2.875 bpw (3), 2.87 bpw (3), 1.66 bpw (3), 2.18 bpw (3), 2.68 bpw (3), 4.18 bpw (3), 2.59 bpw (3), 5.13 bpw (3), 2.33 bpw (2), 1.6 bpw (2), 1 bpw (2), 2.55 bpw (2), 2.3 bpw (2), 2.51 bpw (2), 3.35 bpw (2), 4.03 bpw (2), 1.7 bpw (2), 7.5 bpw (2), 4.3 bpw (2), 3.22 bpw (2), 3.04 bpw (2), 2.06 bpw (2), 4.45 bpw (2), 6.1 bpw (2), 2.49 bpw (2), 3.92 bpw (2), 35 bpw (2), 5.04 bpw (2), 3.48 bpw (2), 2.72 bpw (2), 4.04 bpw (2), 3.06 bpw (2), 4.49 bpw (2), 8.6 bpw (2), 5.08 bpw (2), 3.23 bpw (2), 2.375 bpw (2), 5.66 bpw (2), 3.41 bpw (2), 8.68 bpw (2), 4.14 bpw (2), 4.91 bpw (1), 2.35 bpw (1), 2.66 bpw (1), 2.73 bpw (1), 4.58 bpw (1), 1.75 bpw (1), 1.35 bpw (1), 3.63 bpw (1), 4.83 bpw (1), 4.2 bpw (1), 3.12 bpw (1), 1.2 bpw (1), 1.3 bpw (1), 1.45 bpw (1), 2.76 bpw (1), 4.02 bpw (1), 6.66 bpw (1), 6.38 bpw (1), 4.75 bpw (1), 4.06 bpw (1), 3.57 bpw (1), 3.53 bpw (1), 2.36 bpw (1), 2.64 bpw (1), 2.93 bpw (1), 3.11 bpw (1), 3.29 bpw (1), 4.61 bpw (1), 3.36 bpw (1), 3.15 bpw (1), 7.9 bpw (1), 4.28 bpw (1), 3.82 bpw (1), 5.22 bpw (1), 2.04 bpw (1), 3.8 bpw (1), 3.125 bpw (1), 2.54 bpw (1), 2.32 bpw (1), 3.87 bpw (1), 2.53 bpw (1), 3.38 bpw (1), 2.6 bpw (1), 1.14514 bpw (1), 2.86 bpw (1), 2.67 bpw (1), 3.74 bpw (1), 4.9 bpw (1), 4.77 bpw (1), 1.62 bpw (1), 1.61 bpw (1), 2.58 bpw (1), 1.13 bpw (1), 4.26 bpw (1), 5.65 bpw (1), 3.88 bpw (1), 1.55 bpw (1), 1.51 bpw (1), 2.81 bpw (1), 3.84 bpw (1), 2.71 bpw (1), 1.38 bpw (1), 2.85 bpw (1), 5.25 bpw (1), 4.875 bpw (1), 4.23 bpw (1), 3.33 bpw (1), 6.2 bpw (1), 3.56 bpw (1), 4.48 bpw (1), 3.67 bpw (1), 4.07 bpw (1), 4.55 bpw (1), 2.82 bpw (1), 5.89 bpw (1), 2.46 bpw (1), 2.17 bpw (1), 4.36 bpw (1), 2.44 bpw (1), 4.139 bpw (1), 5.137 bpw (1), 6.136 bpw (1), 6.84 bpw (1), 7.76 bpw (1), 3.21 bpw (1), 4.34 bpw (1), 3.79 bpw (1), 2.56 bpw (1), 6.17 bpw (1), 2.79 bpw (1)

</details>


### Uploaders

Uploader = the Hugging Face account in front of the slash. Top 3 ranked by downloads in the last 30 days; in brackets: number of repos, downloads.

| Format | Uploaders | 1st | 2nd | 3rd | Most downloaded repo |
|---|---:|---|---|---|---|
| GGUF | 42,218 | unsloth (401, 129.0 M) | mradermacher (75,531, 82.2 M) | AtomicChat (143, 28.8 M) | unsloth/Qwen4-35B-A3B-GGUF |
| MLX | 5,344 | lmstudio-community (333, 30.3 M) | mlx-community (5,694, 12.5 M) | ornith-ai (8, 2.7 M) | mlx-community/parakeet-tdt-0.6b-v3 |
| GSQ-RCO | 238 | ISTA-DASLab (7, 18.3 M) | ukisai (4, 5.4 M) | SC117 (4, 4.4 M) | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
| NVFP4 | 1,939 | nvidia (98, 8.6 M) | unsloth (19, 5.0 M) | ornith-ai (4, 2.3 M) | nvidia/Qwen3.6-35B-A3B-NVFP4 |
| FP8 | 2,509 | Qwen (41, 17.1 M) | RedHatAI (208, 2.8 M) | unsloth (104, 2.0 M) | Qwen/Qwen3.8-27B-FP8 |
| compressed-tensors | 2,937 | cyankiwi (329, 5.1 M) | unsloth (52, 5.0 M) | RedHatAI (459, 4.7 M) | unsloth/Qwen3.8-27B-NVFP4 |
| Basalt / STQ | 175 | jesdga (9, 14.6 M) | Shockem (7, 1.1 M) | florian862-art (9, 878.5 k) | jesdga/Qwen3.8-Flash-Next-Basalt |
| AWQ | 1,635 | Qwen (40, 7.9 M) | QuantTrio (49, 1.5 M) | hugging-quants (5, 989.9 k) | Qwen/Qwen3-14B-AWQ |
| Ternary | 329 | prism-ml (27, 10.2 M) | AtomicChat (7, 167.1 k) | OS-Software (5, 132.7 k) | prism-ml/Ternary-Bonsai-2-9B-gguf |
| Strata | 97 | strata-engine (4, 2.1 M) | Maximilian228 (7, 1.9 M) | SC117 (2, 893.6 k) | strata-engine/Qwen4-35B-A3B-Strata |
| GPTQ | 1,943 | sfumato-ai (4, 2.3 M) | Maximilian228 (9, 1.0 M) | Qwen (74, 1.0 M) | sfumato-ai/MiniMax-H3-INT4 |
| bitsandbytes (NF4/8-bit) | 8,860 | unsloth (430, 2.9 M) | farbodtavakkoli (1, 171.0 k) | openbmb (6, 109.5 k) | unsloth/mistral-7b-v0.3-bnb-4bit |
| EXLR8 | 8 | kindlingai (36, 2.6 M) | bertholomus (3, 58.6 k) | ZOFAR-LAB (1, 203) | kindlingai/glm-5.3-exlr8-k2-k3-k4 |
| MXFP4 | 485 | amd (63, 245.7 k) | mlx-community (122, 192.5 k) | soyaakinohara (1, 166.3 k) | soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF |
| AutoRound | 250 | Intel (55, 478.6 k) | Lorbus (2, 228.0 k) | LeaderboardModel1 (162, 139.1 k) | Lorbus/Qwen3.6-27B-int4-AutoRound |
| EXL3 | 552 | Mia-AiLab (47, 56.3 k) | malaiwah (10, 47.5 k) | bertholomus (7, 33.6 k) | malaiwah/GLM-5.2-EXL3-FQ-segments |
| ROCmFPX | 32 | Harsha001 (44, 139.1 k) | ArtomYuan (6, 75.5 k) | rcmorano (32, 23.9 k) | ArtomYuan/Qwen3.8-Flash-Next-ROCmFPX |
| Quark | 47 | amd (38, 156.5 k) | amd-quark (30, 11.0 k) | mradermacher (2, 908) | amd/MiniMax-M3.1-Flash-Quark-MXFP4 |
| BitNet | 210 | microsoft (6, 116.2 k) | mradermacher (26, 10.3 k) | RichardErkhov (21, 4.6 k) | microsoft/VibeVoice-ASR-BitNet |
| INT8 W8A8 | 379 | RedHatAI (91, 72.4 k) | JoaoZaokk (1, 6.5 k) | Avesed (4, 5.8 k) | RedHatAI/Mistral-Small-24B-Instruct-2501-quantized.w8a8 |
| EXL2 | 443 | LoneStriker (3,103, 48.2 k) | Zoyd (694, 8.5 k) | Dracones (300, 3.9 k) | icefog72/IceWhiskeyRP-7b-8bpw-exl2 |
| HQQ | 62 | taobao-mnn (60, 101.5 k) | SocialLocalMobile (3, 1.2 k) | elrashid (27, 505) | taobao-mnn/Qwen3-4B-MNN |
| FITQ | 32 | karwin7664 (30, 16.4 k) | aktor-lab (6, 7.6 k) | IHaBiS (5, 7.2 k) | IHaBiS/MiniMax-H3-FITQ |
| TFQ | 11 | TensorFold (19, 4.8 k) | doth4580 (8, 947) | aakaashj (4, 783) | TensorFold/Qwen4-35B-A3B-TFQ-4.60 |
| AQLM | 24 | ISTA-DASLab (47, 1.6 k) | Devy1 (44, 1.3 k) | TheStageAI (4, 883) | TheStageAI/gemma-4-E2B-it |
| QuIP# | 25 | brain-lab (3, 424) | nm-testing (4, 284) | alirezamsh (1, 158) | nm-testing/Llama-3.2-1B-Instruct-quip-w4a16 |
| VPTQ | 6 | VPTQ-community (83, 994) | Tiberiw (9, 39) | alpindale (1, 17) | VPTQ-community/Meta-Llama-3.1-8B-Instruct-v12-k65536-4096-woft |

### Runtime formats (not counted above)

Files made for one runtime or device. Many of these models are quantized (INT4/INT8 …), many are not, so they are not in the totals or the tables above.

| Runtime format | Made by | Runs in | Runs on | Model repos | Downloads (30 days) |
|---|---|---|---|---:|---:|
| ONNX | Microsoft / Linux Foundation | ONNX Runtime, Transformers.js | everything | 72,409 | 617.8 M |
| OpenVINO | Intel | OpenVINO, Optimum Intel | Intel CPUs, GPUs, NPUs | 3,736 | 304.6 M |
| Core ML | Apple | Core ML, WhisperKit | iPhone, iPad, Mac | 3,690 | 137.3 M |
| TFLite | Google | TensorFlow Lite | phones, edge | 2,885 | 34.7 M |
| CTranslate2 | OpenNMT / Systran | CTranslate2, faster-whisper | CPU, NVIDIA | 4,141 | 28.2 M |
| LiteRT-LM | Google | LiteRT-LM | Android, phones, edge | 813 | 5.2 M |
| ExecuTorch | Meta (PyTorch) | ExecuTorch | phones, edge | 982 | 939.5 k |
| MLC LLM | MLC AI (CMU) | MLC LLM, WebLLM | phones, browsers (WebGPU), GPUs | 980 | 379.2 k |
| TensorRT | NVIDIA | TensorRT, TensorRT-LLM | NVIDIA | 361 | 189.2 k |
| RKLLM (Rockchip) | Rockchip | RKLLM | Rockchip NPUs (RK3588 …) | 227 | 26.1 k |
| Qualcomm QNN | Qualcomm | QNN / ONNX Runtime QNN | Snapdragon NPUs | 313 | 16.4 k |

### How to read the numbers

- **Downloads ≠ users.** Hugging Face counts download requests for a repo (one per `config.json`/weights fetch). Repeated downloads, CI and mirrors all count.
- **The rows overlap.** GSQ-RCO, Ternary and many NVFP4/MXFP4 repos are also GGUF files; NVFP4 and FP8 repos are often stored as compressed-tensors. Don't add the rows up.
- **Two ways of counting.** GGUF, MLX, GPTQ, AWQ, bitsandbytes, compressed-tensors, AutoRound, HQQ, AQLM and VPTQ use the Hugging Face library/tag filter. All others search the repo *name* (e.g. `exl3`, `nvfp4`) and keep only names that match a stricter pattern (so `fitq` does not count `FitQuest`). They miss repos that don't name the format, and a few unrelated repos can remain.
- **"New"** (orange on the slides) means the format's first repo on Hugging Face is from 2026.
- **"Made by"** is who designed the format or method, not who uploads it. The engine lists come from the pages in [`formats/`](formats/) and are not complete.
- **BF16** has no count: almost every original model is BF16.

To refresh (≈5 minutes, no token needed):

```bash
python3 scripts/hf_stats.py > data/hf-stats-$(date +%F).json && python3 scripts/hf_quant_types.py > data/hf-quant-types-$(date +%F).json && python3 scripts/make_stats_md.py
```

<!-- stats:end -->

## Three ideas to remember

1. **Scalar vs. trellis/codebook.** Scalar formats (FP8, INT8, NVFP4, MXFP4, GPTQ, AWQ, most GGUF) round each weight on its own: simple and fast. Trellis/codebook formats (EXL3, EXLR8, FITQ, STQ, GGUF I-quants) encode groups of weights together: better quality below 4 bits, more work to decode.
2. **Decode speed ≈ bytes read per token.** For one user, fewer bits per weight usually means faster answers. For prefill and many users, what counts is whether the GPU has native tensor cores for the format (e.g. FP4 on Blackwell).
3. **Format ≠ method ≠ file layout.** NVFP4 is a number format; GPTQ is a way to round into it; ModelOpt and compressed-tensors are two ways to store the same NVFP4 weights in files.
