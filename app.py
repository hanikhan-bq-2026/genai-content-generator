import gradio as gr
from groq import Groq

client = Groq(api_key="APNI_KEY_YAHAN")

def generate(topic, choice):
    try:
        prompt = f"Write a 200 words blog on {topic} in simple English"
        if choice == "Instagram Caption":
            prompt = f"Write a catchy Instagram caption with 5 hashtags on {topic}"
        if choice == "Email":
            prompt = f"Write a professional email on {topic}"
        chat = client.chat.completions.create(messages=[{"role": "user", "content": prompt}], model="openai/gpt-oss-20b")
        return chat.choices[0].message.content
    except Exception as e:
        return f"ASAL MASLA YE HAI: {e}"

gr.Interface(fn=generate, inputs=[gr.Textbox(label="Topic likho"), gr.Radio(["Blog", "Instagram Caption", "Email"])], outputs="text", title="Project 7 - Content Generator").launch()
