# GPTQ

**What it is:** A *rounding method* (2022) more than a file format: it decides how to round weights so the layer output changes as little as possible. Classic output: INT4 weights with 16-bit activations (W4A16).

| | |
|---|---|
| Bits per weight | Usually ~4.25 (INT4 + one scale per 128 weights); 2–8 possible |
| Quality | Good at 4 bit, drops fast below |
| Hardware | Any NVIDIA GPU (Marlin / ExLlama kernels), also others |
| Tools | llm-compressor, GPTQModel, vLLM, SGLang, Transformers |

**How it works:** Feeds some calibration text through the model, measures which input directions matter (a Hessian), and rounds weights one column at a time while correcting the remaining columns for the error.

**Good for:** Small 4-bit models on any GPU; also used to round *other* formats better (e.g. GPTQ + NVFP4).
**Not good for:** Below 4 bits (trellis / codebook formats do better).
