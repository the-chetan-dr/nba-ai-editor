
import gradio as gr
from PIL import Image, ImageDraw
from llm_agent import ask_gpt
from mask_generator import generate_mask
from inpaint import send_inpaint_request
import json
import os


def create_dummy_image():
    img = Image.new("RGB", (512, 512), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    draw.text((10, 10), "NBA Art - Original", fill=(0, 0, 0))
    return img

chat_history = []
last_image = create_dummy_image()

def respond(message, chat):
    global chat_history, last_image
    gpt_response = ask_gpt(message, chat_history)
    chat_history.append((message, gpt_response))

    try:
        edit_data = json.loads(gpt_response)
        if edit_data.get("action") == "replace":
            target = edit_data.get("target")
            new_obj = edit_data.get("new_object")

            mask_path = generate_mask(last_image, target)
            mask_img = Image.open(mask_path)
            prompt = f"replace {target} with {new_obj}"
            last_image = send_inpaint_request(last_image, mask_img, prompt)

    except Exception as e:
        print("[Error in editing]:", e)

    return chat_history, last_image


with gr.Blocks() as demo:
    gr.Markdown(" NBA Art Assistant with GPT-4o")

    chatbot = gr.Chatbot()
    prompt = gr.Textbox(placeholder="Type something like: Replace basketball with football", label="Your Prompt")
    image_output = gr.Image(type="pil", label="Edited Image")

    def on_submit(msg):
        updated_chat, img = respond(msg, chat_history)
        return updated_chat, img

    prompt.submit(on_submit, inputs=prompt, outputs=[chatbot, image_output])

if __name__ == "__main__":
    print("Launching NBA Editor...")
    demo.launch(server_name="127.0.0.1", server_port=7861, share=True)

