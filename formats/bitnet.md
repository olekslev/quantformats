# BitNet b1.58 (Microsoft)

**What it is:** Microsoft's design for models whose weights are only −1, 0 or +1 (~1.58 bits), *trained that way from the start*. Example: `microsoft/bitnet-b1.58-2B-4T`. The Ternary (Bonsai) page covers a related newer family.

| | |
|---|---|
| Bits per weight | ~1.58 (stored as 2-bit `I2_S`, or `TL1` / `TL2` lookup layouts, or GGUF `TQ1_0` / `TQ2_0`) |
| Quality | Close to same-size full-precision models, but only small models (≤ ~8B) exist so far |
| Hardware | CPUs (x86, ARM) first; GPUs with special kernels |
| Tools | bitnet.cpp, llama.cpp (TQ types), Transformers |

**How it works:**
- Linear layers use ternary weights plus one scale; activations are 8-bit.
- Matrix multiply becomes additions and subtractions → very fast and energy-efficient on CPUs.

**Good for:** Running on CPUs, phones and edge devices with tiny memory.
**Not good for:** Existing models — you can't convert one to BitNet without retraining. Few models.
