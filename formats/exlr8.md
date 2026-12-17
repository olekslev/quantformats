# EXLR8

**What it is:** An open quantization format by Kindling AI for big MoE models at low bit rates, built on the EXL3 trellis code. Repo: github.com/kindlingai/exlr8 (MIT / Apache-2.0). Served by the gr8 engine on DGX Spark.

| | |
|---|---|
| Bits per weight | Every routed expert stored at 2, 3 and 4 bits; a manifest picks the mix at load time (~2.25–4, `home` mix ≈ 3.25) |
| Quality | Calibrated rounding (LDLQ/GPTQ against ~2M-token Hessians); no public comparison to other formats yet |
| Hardware | NVIDIA with FP8 tensor cores; built for DGX Spark (GB10) clusters, TP = 3–7 |
| Tools | `exlr8writer` (Python writer), PyTorch reference loader, CUDA kernels; engines: gr8, TensorFold; releases: GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash |

**How it works:**
- Same codec as EXL3: Hadamard rotation, 16×16 tiles, trellis bit stream picked by Viterbi search.
- Codebook values are rounded to FP8 E4M3 *inside* the search, so decoded weights are exact FP8 → prefill on FP8 tensor cores. (A stock EXL3 decoder reads worse weights from the same files.)
- Each expert is encoded three times (K2/K3/K4). The manifest chooses a width per 128-channel "half" (gate/up) or per expert (down) — change the size without re-encoding. Cost: ~819 GB on disk for GLM-5.3 with all three widths.
- One shared hidden-side rotation per layer → the activation is rotated once per token, not once per active expert.
- Fixed sharding rule `rank = (16e + h + L) mod N`: each node can download only its own slices (≈ 75 GB per node at TP=4).

**Good for:** Huge MoE models across several unified-memory boxes, where decode speed = bytes read per token.
**Not good for:** Single consumer GPUs or other engines; small / dense models. Big download if you want all widths. Very new.
