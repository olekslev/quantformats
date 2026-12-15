# INT8 (W8A8 / W8A16)

**What it is:** 8-bit integers for weights (and in W8A8 also for activations). The older cousin of FP8.

| | |
|---|---|
| Bits per weight | 8 (+ one scale per row) |
| Quality | ~99 % of BF16 with SmoothQuant or rotations |
| Hardware | INT8 tensor cores on almost every NVIDIA GPU since Turing/Ampere, also AMD, Intel, Apple |
| Tools | llm-compressor (SmoothQuant + GPTQ), vLLM, TensorRT-LLM |

**How it works:** Weights are rounded to integers −127…127 with one scale per output row. For W8A8, activations are quantized per token at run time; SmoothQuant first moves "outliers" from activations into weights so that works.

**Good for:** GPUs without FP8 (Ampere, e.g. RTX 3090 / A100).
**Not good for:** Newer GPUs where FP8 or FP4 is faster and simpler.
