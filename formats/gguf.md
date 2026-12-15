# GGUF (llama.cpp formats)

**What it is:** The file format of llama.cpp (and Ollama, LM Studio). One file holds weights, tokenizer and settings. Inside it there are many quant types.

| | |
|---|---|
| Bits per weight | ~1.6 to 8.5, many choices |
| Quality | Good to very good; IQ types are best at very low bits |
| Hardware | CPU, NVIDIA, AMD, Intel, Apple Metal, Vulkan — the most portable |
| Tools | llama.cpp, Ollama, LM Studio, Unsloth (dynamic "UD" quants) |

**Main quant families:**
- `Q8_0`, `Q4_0` …: simple blocks of 32 with one scale.
- **K-quants** (`Q2_K` … `Q6_K`): "super-blocks" of 256 with scales inside scales; the usual choice (`Q4_K_M`, `Q5_K_M`).
- **I-quants** (`IQ1_S` … `IQ4_XS`): codebook / lattice quants for 1–4 bits, best with an "importance matrix" from calibration text.

**Good for:** Running anywhere, mixing CPU and GPU, very small sizes.
**Not good for:** Peak speed on Blackwell compared with native NVFP4 engines.
