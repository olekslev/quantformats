# FITQ (Fewest-Instruction Trellis Quantization)

**What it is:** A brand-new (Dec 2026) open trellis format by Morrowmake, designed to be as cheap to decode as possible. Repo: github.com/Morrowmake/fitq.

| | |
|---|---|
| Bits per weight | 2, 2.5, 3, 3.5, 4, 5, 6 (per layer / per expert) + 8-bit option |
| Quality | Claims ~15–27 % lower KL than EXL3 / TFQ3 at equal size (own numbers; no NVFP4 comparison) |
| Hardware | Serving kernels tested only on Ampere (`sm_80/86`); Blackwell compiled but untested |
| Tools | `fitq` converter (CUDA / Metal / ROCm), TensorFold engine |

**How it works:**
- Weights rotated with Hadamard transforms, stored in 16×16 tiles as trellis bit streams.
- A tiny integer formula (1–2 multiplies + masks) turns 32 bits of state into 4 weights: ~1 instruction per weight, no lookup tables.
- Weights come out directly as INT8 → INT8 matrix units; activations are also quantized to 8 bits per token.
- Self-verifying file: SHA-256 for every tensor.

**Good for:** Smaller files than NVFP4 at similar quality → faster decode on bandwidth-limited machines.
**Not good for (yet):** Production on Blackwell; prefill on Blackwell (INT8 is half the speed of FP4 tensor cores). Needs a lot of engine work.
