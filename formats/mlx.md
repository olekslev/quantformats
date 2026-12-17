# MLX quants (Apple)

**What it is:** The quantized weight format of Apple's MLX framework, for Macs with Apple silicon (M-series). Very common on Hugging Face (`mlx-community`, `lmstudio-community`, repos ending in `-MLX-4bit` etc.).

| | |
|---|---|
| Bits per weight | 2, 3, 4, 5, 6, 8 (+ scale and bias per group: 4-bit at group 64 ≈ 4.5 bpw); newer MLX also has MXFP4 / NVFP4 / MXFP8 modes |
| Quality | Plain rounding (like GGUF's simple types); 4-bit is the usual choice, 8-bit is near-lossless |
| Hardware | Apple silicon only (Metal / unified memory) |
| Tools | `mlx-lm` (`mlx_lm.convert -q`), LM Studio, Ollama's MLX backend, TensorFold |

**How it works:**
- Each row of a weight matrix is cut into groups (default 64 values).
- Each group gets a scale and a bias (min); every weight is rounded to an integer level between them ("affine" quantization).
- Stored as normal safetensors plus a `quantization` block in `config.json`; you can mix bit widths per layer.

**Good for:** The easiest fast way to run models on a Mac; uses unified memory directly.
**Not good for:** Anything that isn't a Mac. Below 4 bits, quality drops faster than trellis or I-quant formats.
