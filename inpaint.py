
import requests
import base64
from PIL import Image
from io import BytesIO
import os

def pil_to_base64(image):
    buffered = BytesIO()
    image.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()

def base64_to_pil(b64_str):
    return Image.open(BytesIO(base64.b64decode(b64_str)))

def send_inpaint_request(original_image, mask_image, prompt):
    url = "http://127.0.0.1:7860/sdapi/v1/img2img"

    payload = {
        "init_images": [pil_to_base64(original_image)],
        "mask": pil_to_base64(mask_image),
        "prompt": prompt,
        "denoising_strength": 0.75,
        "mask_blur": 5,
        "inpainting_fill": 1,
        "inpaint_full_res": True,
        "inpaint_full_res_padding": 32,
        "sampler_name": "Euler a",
        "steps": 30,
        "cfg_scale": 7,
        "width": original_image.width,
        "height": original_image.height,
    }

    headers = {"Content-Type": "application/json"}
    response = requests.post(url, json=payload, headers=headers)
    r = response.json()

    result_img = base64_to_pil(r['images'][0])
    return result_img
