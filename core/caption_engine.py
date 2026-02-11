import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_caption(quote):
    prompt = f"""
    Create a short, emotional, human Instagram caption based on this quote:
    "{quote}"

    Add emojis and 5 hashtags.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()
