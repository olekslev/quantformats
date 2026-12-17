# MXFP4

**What it is:** The open "microscaling" 4-bit float from the OCP standard (AMD, Arm, Intel, Meta, Microsoft, NVIDIA, Qualcomm). Used for example by gpt-oss.

| | |
|---|---|
| Bits per weight | ~4.25 (4 bits + one 8-bit scale per 32 weights) |
| Quality | Usually a bit below NVFP4 (coarser scales) |
| Hardware | Native on Blackwell and newer AMD GPUs; emulated elsewhere |
| Tools | llm-compressor, vLLM, ModelOpt, TensorFold, many others |

**How it works:** Same E2M1 values as NVFP4, but blocks of 32 and the block scale is only a power of two (E8M0). Simpler, slightly less precise.

**Good for:** Hardware other than NVIDIA; models released in it.
**Not good for:** Best 4-bit quality on Blackwell (NVFP4 is usually better).

**Family:** MXFP6 (~6.25 bpw) and MXFP8 (~8.25 bpw) use the same idea with more bits. "MXFP4xFP8" checkpoints put experts in MXFP4 and the rest in FP8.
