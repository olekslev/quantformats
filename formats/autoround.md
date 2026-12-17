# AutoRound (Intel)

**What it is:** Intel's open quantization method and tool (github.com/intel/auto-round). It tunes how each weight is rounded, then exports to common formats. Repos usually end in `-int4-AutoRound`.

| | |
|---|---|
| Bits per weight | 2, 3, 4, 8 (4-bit, group 128 most common), mixed bits possible |
| Quality | Usually at or above GPTQ/AWQ at 4 bit, better at 2–3 bit (Intel's numbers) |
| Hardware | NVIDIA, Intel CPUs/GPUs, AMD — depends on the export format |
| Tools | `auto-round`; runs in Transformers, vLLM, SGLang, llama.cpp (GGUF export) |

**How it works:**
- Like GPTQ, it is a *rounding method*, not a new number format.
- It learns, with a few hundred calibration samples, whether each weight rounds up or down and how to clip each group, using signed gradient descent (a few hundred steps per layer).
- Exports as its own `auto_round` layout, or as GPTQ, AWQ or GGUF.

**Good for:** Better 2–4-bit quants that still run in the usual engines.
**Not good for:** Fast quantizing on a weak machine — tuning takes longer than plain GPTQ.
