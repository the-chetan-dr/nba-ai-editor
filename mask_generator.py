
import torch
from transformers import CLIPSegProcessor, CLIPSegForImageSegmentation
from PIL import Image
import numpy as np
import cv2
import os


processor = CLIPSegProcessor.from_pretrained("CIDAS/clipseg-rd64-refined")
model = CLIPSegForImageSegmentation.from_pretrained("CIDAS/clipseg-rd64-refined")
model.eval()

def generate_mask(image: Image.Image, prompt: str, output_path="mask.png"):
    inputs = processor(text=[prompt], images=[image], padding="max_length", return_tensors="pt")

    with torch.no_grad():
        outputs = model(**inputs)
        preds = outputs.logits[0][0].cpu().numpy()

    
    norm_preds = (preds - preds.min()) / (preds.max() - preds.min())
    binary_mask = (norm_preds > 0.3).astype(np.uint8) * 255

 
    binary_mask = cv2.resize(binary_mask, image.size)
    cv2.imwrite(output_path, binary_mask)

    return output_path
