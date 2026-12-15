# NVFP4

**What it is:** NVIDIA's 4-bit floating-point format for Blackwell GPUs. Tortoise uses it for both of its models.

| | |
|---|---|
| Bits per weight | ~4.5 (4 bits + one 8-bit scale per 16 weights) |
| Quality | ~95–98 % of BF16 on small models, >99 % on large ones (Red Hat numbers); QAD can bring it near BF16 |
| Hardware | Native FP4 tensor cores on Blackwell only (B200, RTX 50xx / PRO 6000 `sm_120`, DGX Spark `sm_121`) |
| Tools | NVIDIA ModelOpt, llm-compressor, TensorRT-LLM, vLLM, SGLang, tortoise |

**How it works:**
- Every weight is an E2M1 value (16 codes: ±0, ±0.5, ±1, ±1.5, ±2, ±3, ±4, ±6).
- Every block of 16 weights has an FP8 (E4M3) scale.
- Every tensor has one extra FP32 scale.

**Two file layouts of the same format:**
- *ModelOpt* (NVIDIA checkpoints): `weight`, `weight_scale`, `weight_scale_2`, `input_scale`.
- *compressed-tensors* (llm-compressor / Red Hat): `weight_packed`, `weight_scale`, `weight_global_scale` (global scale stored the other way round).

**Good for:** Blackwell — small and fast for both decode and prefill.
**Not good for:** Older GPUs (no FP4 tensor cores, needs slow emulation). Going below 4 bits.

**Improvements:** "Four Over Six" (block scaled to 4 or 6), GPTQ + Hadamard rotations, quantization-aware distillation (QAD).
