# ROCmFPX

**What it is:** Extra GGUF weight types for AMD GPUs, in forks of llama.cpp (github.com/HV3002/ROCmFPX, also strix.cpp). Popular for AMD Strix Halo (Ryzen AI Max) mini PCs.

| | |
|---|---|
| Bits per weight | 4, 6 and 8-bit tiers (e.g. `Q4_0_ROCMFP4_FAST`, `Q6_0_ROCMFPX`, `Q8_0_ROCMFPX`) |
| Quality | Close to the matching Q4_0 / Q6 / Q8_0 GGUF types (uploaders' numbers) |
| Hardware | AMD GPUs via HIP/ROCm and Vulkan; CPU fallback |
| Tools | ROCmFPX and strix.cpp forks — stock llama.cpp, LM Studio and Ollama cannot load them |

**How it works:**
- Normal GGUF files, but with new tensor types laid out for AMD's floating-point units instead of llama.cpp's integer blocks.
- Some tiers keep chosen layers (attention, "agent" layers) at higher precision.

**Good for:** Faster local inference on AMD hardware.
**Not good for:** Anyone else — needs a fork, and builds change quickly.
