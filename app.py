import gradio as gr
import spaces

@spaces.GPU
def display_image(img):
    return img

with gr.Blocks() as demo:

    gr.Markdown("# My Photo Studio")
    gr.Markdown("Upload an image and explore editing options!")

    with gr.Row():
        image = gr.Image(label="Upload Image")
        preview = gr.Image(label="Image Preview")

    with gr.Row():
        gr.Slider(0, 100, value=50, label="Brightness")
        gr.Slider(0, 100, value=50, label="Contrast")

    with gr.Row():
        gr.Button("Crop Image")
        gr.Button("Save Image")

    image.change(
        fn=display_image,
        inputs=image,
        outputs=preview
    )

demo.launch()