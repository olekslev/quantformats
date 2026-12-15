# Basalt pack (.basalt) and STQ-Trellis

**What it is:** The model file of the Basalt engine (github.com/jesdga95/basalt, MIT), plus its own low-bit "STQ-Trellis" quantization.

| | |
|---|---|
| Bits per weight | Depends on the pack (NVFP4, int8, GGUF types…); STQ-Trellis 1.5–4.0, mixed per expert |
| Quality | Basalt reports lower KL than other packs at matched size (own numbers) |
| Hardware | Blackwell `sm_120` (Linux / Windows) and DGX Spark / RTX Spark `sm_121` |
| Tools | Basalt `convert.py` (from GGUF or Hugging Face checkpoints) |

**How it works:**
- `.basalt` = one file (or `-01`, `-02` … parts) with a 64 KiB header and SHA-256-checked sections: weights, tokenizer, chat template, drafter, vision parts.
- STQ-Trellis (`v8` packs) gives each MoE expert its own trellis bit rate; available for DeepSeek-V4.1-Flash and Qwen4-35B-A3B.

**Good for:** Running in Basalt; very large MoE models with experts in RAM.
**Not good for:** Other engines — it is Basalt-only. Little public documentation of the STQ math.
