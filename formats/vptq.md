# VPTQ (Vector Post-Training Quantization)

**What it is:** A Microsoft research method for ~2-bit models (github.com/microsoft/VPTQ), released mostly by `VPTQ-community`.

| | |
|---|---|
| Bits per weight | ~1–4 (repo names like `v8-k65536-256`: vector length 8, 65,536 centroids) |
| Quality | Good at 2 bit on Llama/Qwen models (own numbers) |
| Hardware | NVIDIA GPUs |
| Tools | `vptq` package, Transformers |

**How it works:**
- Groups of weights (vectors) are replaced by the index of the nearest entry in a large codebook, found with second-order (Hessian) information.
- Optional residual codebooks and outlier handling.

**Good for:** Very small models with good quality, research.
**Not good for:** Mainstream engines — little support, few new models.
