# HQQ (Half-Quadratic Quantization)

**What it is:** A fast, calibration-free method by Mobius Labs (github.com/mobiusml/hqq). Quantizes a 70B model in minutes without any calibration data.

| | |
|---|---|
| Bits per weight | 1–8 (4-bit and 2-bit most used), group sizes 32–128 |
| Quality | Close to GPTQ/AWQ at 4 bit without calibration data; weaker at 2 bit |
| Hardware | NVIDIA GPUs (gemlite / torchao kernels), CPU |
| Tools | `hqq`, Transformers, torchao; some engines load HQQ through these kernels |

**How it works:**
- Picks the zero-point and scale of each group by solving a small optimization on the weights only (half-quadratic splitting), so no inputs are needed.
- Can quantize on the fly while loading a model.

**Good for:** Quick quants of any model, also non-LLMs, when you have no calibration data.
**Not good for:** Best possible quality at very low bits.
