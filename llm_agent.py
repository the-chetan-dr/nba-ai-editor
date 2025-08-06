import openai
import os
from dotenv import load_dotenv


load_dotenv()
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_gpt(prompt, history=[]):
    system_prompt = (
        "You are an intelligent image editing assistant.\n"
        "From the user prompt, extract specific image editing instructions in JSON format like:\n"
        "{\"action\": \"replace\", \"target\": \"basketball\", \"new_object\": \"football\"}.\n"
        "Only include relevant structured edits."
    )

    messages = [{"role": "system", "content": system_prompt}]
    for user, assistant in history:
        messages.append({"role": "user", "content": user})
        messages.append({"role": "assistant", "content": assistant})
    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        temperature=0.3
    )

    return response.choices[0].message.content.strip()
