# Quark (AMD)

**What it is:** AMD's quantization toolkit. AMD publishes its own quants of big models (`amd/*-Quark-MXFP4`) for Instinct GPUs.

| | |
|---|---|
| Bits per weight | MXFP4 (~4.25), MXFP6, FP8, INT8, INT4 (W4A16 / W4A8) |
| Quality | MXFP4 releases report near-FP8 accuracy on large MoE models (AMD's numbers) |
| Hardware | AMD Instinct MI300 / MI350 / MI355 (ROCm); files also load on other MXFP4-capable engines |
| Tools | `amd-quark`; runs in vLLM and SGLang on ROCm |

**How it works:**
- A toolkit, like NVIDIA ModelOpt: calibration, rounding (incl. GPTQ / SmoothQuant-style methods), and export.
- Saves Hugging Face safetensors with a `quark` quantization config.

**Good for:** Serving big models on AMD datacenter GPUs.
**Not good for:** Consumer or NVIDIA setups — the main targets are AMD Instinct GPUs.
