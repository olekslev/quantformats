# Strata packs (.strata)

**What it is:** The model file of Strata, a free desktop app (github.com/Niko1221/Strata) that runs large MoE models on small GPUs by keeping only the active experts on the card. Example: `strata-engine/Qwen4-35B-A3B-Strata`.

| | |
|---|---|
| Bits per weight | Mixed per expert; Qwen4-35B-A3B packs average 2.13 (Compact), 4.85 (Balanced), 6.21 (Ultra) bits on experts |
| Quality | Same next word as BF16: 97.6 % (Ultra), 96.8 % (Balanced), 89.3 % (Compact) — own test, 36 prompts |
| Hardware | NVIDIA GPU from 6 GB, or a Mac with 16 GB+ |
| Tools | The Strata app only |

**How it works:**
- One `.strata` file per pack: shared layers, all experts, and a small "guide" that predicts which experts are needed next so Strata can prefetch them from RAM or disk.
- Often-used experts and the first/last layers get more bits; rare experts get as few as ~1.8 bits.
- Made with quantization-aware training, not only rounding.
- Extra files: a GGUF lookup table (per-layer embeddings) that stays off the GPU, optional MTP draft file.

**Good for:** Running 35B-class MoE models on a gaming GPU or a normal Mac.
**Not good for:** Other engines — only Strata reads `.strata`. Undocumented format; quality numbers come from a small test.
