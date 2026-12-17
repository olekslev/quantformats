# AQLM (Additive Quantization of Language Models)

**What it is:** A research method from Yandex and IST Austria for extreme compression (around 2 bits) using learned codebooks.

| | |
|---|---|
| Bits per weight | ~1–3 (e.g. "2Bit-1x16", "2Bit-2x8") |
| Quality | Among the best at 2 bit when it came out (2024) |
| Hardware | NVIDIA GPUs, CPU (reference kernels) |
| Tools | `aqlm` package, Transformers; older vLLM versions |

**How it works:**
- Groups of 8 weights are stored as the *sum* of a few codebook vectors; the file only keeps the codebook indices.
- Codebooks and indices are tuned together on calibration data, then the model is fine-tuned a little.

**Good for:** Fitting a model into very little memory.
**Not good for:** Speed — decoding codebooks is slow, and quantizing takes many GPU hours. Few new models.
