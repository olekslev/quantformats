# FP8 (E4M3 / E5M2)

**What it is:** 8-bit floating point. The most common "safe" quantization for serving: almost no quality loss, half the size of BF16.

| | |
|---|---|
| Bits per weight | 8 (+ small scales) |
| Quality | ~99–100 % of BF16 |
| Hardware | Native tensor cores on Ada (`sm_89`), Hopper (`sm_90`) and Blackwell |
| Tools | NVIDIA ModelOpt, llm-compressor, vLLM, SGLang, TensorRT-LLM, TensorFold |

**How it works:** Each weight becomes an 8-bit float (E4M3: 4 exponent bits, 3 mantissa bits; E5M2 is for gradients). One scale per tensor, per channel, or per 128×128 block (the "DeepSeek style").

**Good for:** Production serving when quality matters most; attention layers next to 4-bit experts.
**Not good for:** Squeezing very large models into small memory.
