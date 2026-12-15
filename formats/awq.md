# AWQ (Activation-aware Weight Quantization)

**What it is:** A 4-bit rounding method (MIT, 2023). Like GPTQ it outputs INT4 weights + 16-bit activations (W4A16).

| | |
|---|---|
| Bits per weight | ~4.25 (INT4 + one scale per 128 weights) |
| Quality | Similar to GPTQ at 4 bit |
| Hardware | Any NVIDIA GPU, many backends |
| Tools | llm-compressor, AutoAWQ (archived), vLLM, SGLang |

**How it works:** Finds the ~1 % of weight channels that see the largest activations and scales them up before rounding, so the important weights lose less precision. No per-column error correction, so it is fast to run.

**Good for:** Quick, robust 4-bit quantization; often combined with GPTQ.
**Not good for:** Below 4 bits.
