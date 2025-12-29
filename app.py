import torch
import gradio as gr
from diffusers import StableDiffusionPipeline

# Load model
model_id = "runwayml/stable-diffusion-v1-5"

pipe = StableDiffusionPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float32
)

pipe = pipe.to("cpu")  # CPU mode (change to "cuda" if GPU available)

def generate_image(prompt):
    image = pipe(prompt).images[0]
    return image

# Gradio UI
app = gr.Interface(
    fn=generate_image,
    inputs=gr.Textbox(label="Enter prompt"),
    outputs=gr.Image(label="Generated Image"),
    title="Text to Image Generator",
    description="Generate images using Stable Diffusion"
)

app.launch()
