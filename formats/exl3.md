# EXL3 (ExLlamaV3)

**What it is:** The format of the ExLlamaV3 engine, based on the QTIP trellis method. Lets you pick almost any size, e.g. 2.5 or 3.2 bits per weight.

| | |
|---|---|
| Bits per weight | ~1 to 8, freely chosen |
| Quality | Among the best below 4 bit |
| Hardware | NVIDIA GPUs (ExLlamaV3, TabbyAPI) |
| Tools | ExLlamaV3, TabbyAPI, TensorFold |

**How it works:** Weights are rotated with Hadamard transforms (spreads out outliers), then stored as a *trellis code*: a bit stream where each small window of bits decodes to a few weight values. The encoder searches for the bit stream that best fits the real weights (Viterbi search).

**Good for:** Best quality at 2–4 bits on NVIDIA consumer GPUs.
**Not good for:** Maximum throughput — decoding is ~5 instructions per weight and outputs FP16, so it can become compute-bound on fast-memory GPUs.
