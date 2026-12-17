# QuIP# (Cornell RelaxML)

**What it is:** A research method for 2–4-bit models (relaxml/quip-sharp). Its ideas — Hadamard rotation and lattice codebooks — led to QTIP, which EXL3 is based on.

| | |
|---|---|
| Bits per weight | 2, 3, 4 (E8P codebook) |
| Quality | Strong at 2 bit for its time (2024) |
| Hardware | NVIDIA GPUs |
| Tools | reference code; few engines |

**How it works:**
- "Incoherence processing": random Hadamard rotations remove outliers (same trick as EXL3, EXLR8).
- Groups of 8 weights are rounded to the nearest point of the E8 lattice (the E8P codebook).
- Optional fine-tuning afterwards.

**Good for:** Understanding where today's trellis formats come from.
**Not good for:** Practical use — few models, little engine support.
