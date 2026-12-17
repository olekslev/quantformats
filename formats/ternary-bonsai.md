# Ternary (Bonsai 2, PrismML)

**What it is:** Models whose weights are only −1, 0 or +1 (one "trit", ~1.58 bits of information), released by PrismML as GGUF. Example: `prism-ml/Ternary-Bonsai-2-9B-gguf` (9B vision-language model in ~2–2.5 GB).

| | |
|---|---|
| Bits per weight | ~1.78 (PTQ1_0), ~2.16 (PQ2_0), ~2.28 (Q2_0) — same weights, different packing |
| Quality | Not comparable to a normal quant: the model is *trained* to be ternary |
| Hardware | CPU, CUDA, Metal via llama.cpp |
| Tools | PrismML's llama.cpp fork (all packings); upstream llama.cpp b11556+ for Q2_0 only |

**How it works:**
- Every weight is −1, 0 or +1, times one FP16 scale per group. Matrix multiply becomes mostly additions.
- A blockwise Hadamard rotation is folded into the stored weights; the runtime rotates activations to match. (Older llama.cpp builds lack this and give wrong output without warning.)
- Norms and some small state tensors stay F32.

**Good for:** Very small files and fast decode on phones, laptops and CPUs.
**Not good for:** Quantizing an existing model — ternary only works for models trained for it. Only a few models; custom kernels mostly in a fork.
