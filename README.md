# Text-to-Image Generator (Stable Diffusion + Gradio)

A small Python project that uses Hugging Face Diffusers' Stable Diffusion pipeline and a Gradio UI to generate images from text prompts.

## What this repo contains

- `app.py` - Main script. Loads `runwayml/stable-diffusion-v1-5` with Diffusers and exposes a Gradio interface.
- `requirements.txt` - Python dependencies used by the project.
- `flagged/` - (existing) folder included in the workspace.

## Requirements

- Python 3.8+
- Recommended: virtual environment (venv/conda)
- Packages in `requirements.txt` (torch, diffusers, transformers, accelerate, gradio, pillow)

NOTE: For GPU acceleration you must install a CUDA-compatible `torch` build. See the PyTorch website for the correct command for your CUDA version.

## Installation

1. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

If you need a CUDA-enabled PyTorch, install it following the instructions at https://pytorch.org (for example, a typical command for CUDA 11.8 might be `pip install torch --index-url https://download.pytorch.org/whl/cu118`).

## Usage

Run the app:

```bash
python app.py
```

This starts a Gradio app (by default it launches on http://127.0.0.1:7860). Enter a text prompt and the model will return a generated image.

## Notes and tips

- The project loads `runwayml/stable-diffusion-v1-5` via Diffusers. The first run will download the model weights (several GB).
- If model downloads fail due to access restrictions, authenticate with Hugging Face CLI:

```bash
pip install huggingface-hub
huggingface-cli login
```

or export a token:

```bash
export HUGGINGFACE_TOKEN="<your_token_here>"
```

- CPU vs GPU:
  - The current `app.py` sends the pipeline to CPU (`pipe.to("cpu")`). Change to `pipe.to("cuda")` to use GPU if available.
  - For GPU inference, set `torch_dtype=torch.float16` when loading the pipeline to reduce memory usage and improve speed.

- If you see out-of-memory errors on GPU, try lowering batch sizes, switching to CPU, or using a smaller model.

## Troubleshooting

- Slow or failing on CPU: inference is slow on CPU; use GPU when possible.
- Missing/incorrect torch install: install the correct wheel for your CUDA version.
- Model download blocked: ensure you are logged into Hugging Face or using a model that does not require authentication.

## Credits

- Built with Hugging Face Diffusers and Gradio.
- Model: `runwayml/stable-diffusion-v1-5`.

## License

This repository contains example code. Check licenses for the model and libraries used.

## 👤 Author

Utsav Goel

---

**Happy Coding! 🚀**
