# TFQ (TensorFold Quantization)

**What it is:** TensorFold's own MoE quantization (github.com/ashhart/TFQ), with releases from the `TensorFold` account, e.g. `TensorFold/Qwen4-35B-A3B-TFQ-4.60`.

| | |
|---|---|
| Bits per weight | Mixed per expert, chosen per release: 2.00, 2.50, 3.00, 3.55, 4.05, 4.60 bpw for Qwen4-35B-A3B |
| Quality | KL vs. BF16 published per size on each model card (own numbers) |
| Hardware | Apple Silicon (Metal), NVIDIA (CUDA), AMD (HIP) |
| Tools | TensorFold only |

**How it works:**
- Bits are spread over the experts by how much each one matters ("water-filling"), so the file hits an exact size.
- Experts are decoded with integer math only (no lookup tables) into signed INT8 after a Hadamard rotation (`TFP6 v6`).
- The rest of the model stays 8-bit (`Q8_g64`), embeddings FP8.

**Good for:** Big MoE models on a 24 GB GPU or a 32–64 GB Mac, at a size you pick.
**Not good for:** Other engines — TensorFold-only, and the format changes between versions.
