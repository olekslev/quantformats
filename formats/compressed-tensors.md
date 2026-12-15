# compressed-tensors (llm-compressor)

**What it is:** Not one quantization, but the *checkpoint layout* used by vLLM's llm-compressor (Red Hat / Neural Magic). Normal Hugging Face safetensors plus a `quantization_config` in `config.json` that says how each layer is stored.

| | |
|---|---|
| Bits per weight | Whatever the scheme: FP8, INT8, INT4 (W4A16), NVFP4, MXFP4/6/8, mixes |
| Quality | Depends on scheme and algorithm (GPTQ, AWQ, AutoRound, SpinQuant, QuIP, QAD…) |
| Hardware | Whatever the scheme needs |
| Tools | llm-compressor (makes it), vLLM (runs it natively), SGLang, Transformers |

**How it works:** A recipe (e.g. "GPTQ + NVFP4 for MLP, FP8 for attention, keep router") is applied with calibration data; the result is saved as safetensors with names like `weight_packed`, `weight_scale`, `weight_global_scale`. It can also prune MoE experts (REAP).

**Good for:** Making your own quantized models, mixed precision, expert pruning; Red Hat publishes ready checkpoints (e.g. `RedHatAI/Qwen4-35B-A3B-NVFP4`).
**Not good for:** Engines that expect NVIDIA ModelOpt tensor names (need a small loader change).
