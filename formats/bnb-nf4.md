# bitsandbytes NF4

**What it is:** The 4-bit "NormalFloat" format from the QLoRA paper (2023). Mostly used for *fine-tuning* big models on small GPUs.

| | |
|---|---|
| Bits per weight | ~4.1–4.5 (4 bits + one scale per 64 weights, scales can be quantized too) |
| Quality | OK at 4 bit |
| Hardware | NVIDIA, partly AMD / Intel; dequantizes to BF16 on the fly |
| Tools | bitsandbytes, Hugging Face Transformers / PEFT, Unsloth |

**How it works:** The 16 possible values are chosen to match a normal distribution (where most weights lie), with one scale per block of 64.

**Good for:** QLoRA fine-tuning, quick experiments in Transformers.
**Not good for:** Fast serving — it has no fast inference kernels compared with the others.
