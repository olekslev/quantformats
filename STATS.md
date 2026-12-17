# Hugging Face statistics per format

Counted on 2026-12-17 with [`scripts/hf_stats.py`](scripts/hf_stats.py); this page is built by [`scripts/make_stats_md.py`](scripts/make_stats_md.py) (raw data: [`data/hf-stats-2026-12-17.json`](data/hf-stats-2026-12-17.json)).

## Repos and downloads

Sorted by downloads in the last 30 days.

| Format | Model repos | Uploaders | Downloads (30 days) | Downloads (all time) | Most downloaded repo |
|---|---:|---:|---:|---:|---|
| GGUF | 236,446 | 42,181 | 738,322,336 | 3,852,571,856 | unsloth/Qwen4-35B-A3B-GGUF |
| MLX | 33,354 | 5,341 | 56,939,285 | 541,160,770 | mlx-community/parakeet-tdt-0.6b-v3 |
| GSQ-RCO | 505 | 266 | 34,801,348 | 74,820,514 | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
| NVFP4 | 5,945 | 1,938 | 34,230,707 | 341,690,213 | nvidia/Qwen3.6-35B-A3B-NVFP4 |
| FP8 | 6,877 | 2,510 | 32,348,603 | 517,488,451 | Qwen/Qwen3.8-27B-FP8 |
| compressed-tensors | 12,203 | 2,936 | 26,469,704 | 455,685,101 | unsloth/Qwen3.8-27B-NVFP4 |
| Basalt / STQ | 377 | 190 | 21,831,103 | 25,473,277 | jesdga/Qwen3.8-Flash-Next-Basalt |
| AWQ | 8,612 | 1,635 | 15,293,937 | 405,812,216 | Qwen/Qwen3-14B-AWQ |
| Ternary | 766 | 345 | 11,107,584 | 32,401,150 | prism-ml/Ternary-Bonsai-2-9B-gguf |
| Strata | 291 | 186 | 8,535,510 | 12,278,397 | strata-engine/Qwen4-35B-A3B-Strata |
| GPTQ | 9,392 | 1,943 | 6,015,154 | 153,378,993 | sfumato-ai/MiniMax-H3-INT4 |
| bitsandbytes (NF4/8-bit) | 43,280 | 8,858 | 3,798,323 | 158,381,955 | unsloth/mistral-7b-v0.3-bnb-4bit |
| EXLR8 | 48 | 8 | 2,634,945 | 4,775,449 | kindlingai/glm-5.3-exlr8-k2-k3-k4 |
| MXFP4 | 2,060 | 485 | 1,282,032 | 18,445,212 | soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF |
| EXL3 | 3,150 | 552 | 403,485 | 1,378,700 | malaiwah/GLM-5.2-EXL3-FQ-segments |
| INT8 W8A8 | 1,421 | 379 | 131,027 | 16,353,323 | RedHatAI/Mistral-Small-24B-Instruct-2501-quantized.w8a8 |
| EXL2 | 9,119 | 443 | 111,030 | 1,628,919 | icefog72/IceWhiskeyRP-7b-8bpw-exl2 |
| FITQ | 118 | 35 | 36,216 | 36,294 | IHaBiS/MiniMax-H3-FITQ |

## Who made the format, and which engines run it

| Format | Format made by | Engines that run it |
|---|---|---|
| GGUF | ggml / llama.cpp project | llama.cpp, Ollama, LM Studio, KoboldCpp, many apps |
| MLX | Apple | mlx-lm, LM Studio, Ollama (MLX backend) |
| GSQ-RCO | IST Austria DASLab | llama.cpp and all GGUF engines |
| NVFP4 | NVIDIA | TensorRT-LLM, vLLM, SGLang, Tortoise |
| FP8 | NVIDIA / Arm / Intel (OCP standard) | vLLM, SGLang, TensorRT-LLM |
| compressed-tensors | Neural Magic / Red Hat (llm-compressor) | vLLM, SGLang, Transformers |
| Basalt / STQ | jesdga (Basalt) | Basalt |
| AWQ | MIT Han Lab | vLLM, SGLang, Transformers, TensorRT-LLM |
| Ternary | PrismML (Bonsai) | PrismML llama.cpp fork; upstream llama.cpp (Q2_0 only) |
| Strata | Niko1221 (Strata app) | Strata |
| GPTQ | research paper (IST Austria); GPTQModel | vLLM, SGLang, Transformers, ExLlama |
| bitsandbytes (NF4/8-bit) | Tim Dettmers / bitsandbytes | Transformers, PEFT, Unsloth |
| EXLR8 | Kindling AI | gr8 (DGX Spark) |
| MXFP4 | Open Compute Project (AMD, Arm, Intel, Meta, Microsoft, NVIDIA, Qualcomm) | vLLM, SGLang, llama.cpp, MLX |
| EXL3 | turboderp (ExLlamaV3) | ExLlamaV3, TabbyAPI |
| INT8 W8A8 | SmoothQuant (MIT); llm-compressor | vLLM, TensorRT-LLM |
| EXL2 | turboderp (ExLlamaV2) | ExLlamaV2, TabbyAPI |
| FITQ | Morrowmake | TensorFold |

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
