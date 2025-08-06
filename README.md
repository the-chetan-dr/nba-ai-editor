# nba-ai-editor
An AI-powered NBA Image Editor using GPT-4o, Gradio, and Stable Diffusion. Users can chat to edit images—like replacing objects—via GPT-driven commands. It uses CLIPSeg for mask generation, OpenAI for intent parsing, and automatic inpainting through Stable Diffusion WebUI API.

# NBA AI Image Editor with GPT-4o

An AI-powered image editing assistant where users can edit basketball-related images simply by chatting! This tool uses OpenAI GPT-4o to understand natural language prompts, CLIPSeg for segmentation and masking, and Stable Diffusion for inpainting, all wrapped in a user-friendly Gradio interface.

---

## 🚀 Features

-  Chat-driven editing (e.g., "Replace the basketball with a football")
-  GPT-4o-powered image understanding
-  Object masking via CLIPSeg
-  Realistic editing via Stable Diffusion inpainting
-  Simple Gradio-based web interface

---

## 🛠 Requirements

- Python 3.8
- Git
- pip
- OpenAI API key
- At least 8GB RAM (16GB recommended)
- Windows or Linux

---

## 🔧 Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/nba-ai-editor.git
cd nba-ai-editor

