# GSQ-RCO (IST Austria)

**What it is:** Two methods from IST Austria's DASLab that produce normal GGUF files, but much better tuned ones. GSQ rounds each tensor better; RCO decides which GGUF type each tensor gets. Repos: `ISTA-DASLab/*-GSQ-RCO-GGUF` (github.com/IST-DASLab/GSQ, /RCO).

| | |
|---|---|
| Bits per weight | Any target size; releases at ~2.4–3.5 bpw average, mixed per tensor |
| Quality | Qwen3.8-Flash-Next at 3.0 bpw keeps ~99 % of BF16's task average (own numbers) |
| Hardware | Everything llama.cpp runs on (CPU, CUDA, Metal, Vulkan…) |
| Tools | llama.cpp, and anything else that reads GGUF |

**How it works:**
- **GSQ** (Gumbel-Softmax Quantization, arXiv 2604.18556): instead of rounding each weight to the nearest level, it *learns* which level each weight goes to, together with the group scales, using calibration data.
- **RCO** (Riemannian Constrained Optimization, arXiv 2605.00649): picks one GGUF type (Q2_0, IQ2_XS, IQ3_S…) per tensor so the whole file hits a size budget with the least damage.
- The result is a standard GGUF — no new kernels needed.

**Good for:** Better GGUFs at 2–3.5 bits, especially big MoE models. Their Q2_0 builds avoid lookup-table types and are much faster at prefill.
**Not good for:** Making your own quickly — the search needs calibration data and a lot of compute. Few models released so far.
