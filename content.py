import os
import json
import random
import requests

API_KEY = os.getenv"AQ.Ab8RN6INmfQ4670UfBIqNwVQXwwRZ_OrwiwIjfGyIvkDVKs4PA"
MODEL = "gemini-2.5-flash"

TOPICS = [
    "Golgappa",
    "Momos",
    "Pav Bhaji",
    "Chowmein",
    "Aloo Tikki Chaat",
    "Vada Pav",
    "Jalebi",
    "Samosa",
    "Dosa",
    "Indian Street Food"
]

def generate_content():
    topic = random.choice(TOPICS)

    prompt = f"""
    You are an expert Indian street food Instagram Reels creator.

    Create an engaging Hindi/Hinglish video script about {topic}.

    Return ONLY valid JSON in this format:
    {{
      "title": "Catchy Hindi title",
      "script": "30-45 second Hindi voiceover script",
      "description": "Short video description",
      "hashtags": ["#streetfood", "#indianfood"],
      "visual_keywords": [
        "Indian street food vendor cooking",
        "close up delicious food",
        "Indian street market"
      ]
    }}

    Make it exciting, entertaining and suitable for YouTube Shorts,
    Instagram Reels and Facebook Reels.
    """

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/"
        f"models/{MODEL}:generateContent?key={API_KEY}"
    )

    response = requests.post(
        url,
        json={
            "contents": [
                {"parts": [{"text": prompt}]}
            ]
        },
        timeout=60
    )

    response.raise_for_status()

    result = response.json()
    text = result["candidates"][0]["content"]["parts"][0]["text"]

    text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)


if __name__ == "__main__":
    content = generate_content()

    os.makedirs("output", exist_ok=True)

    with open("output/content.json", "w", encoding="utf-8") as file:
        json.dump(content, file, ensure_ascii=False, indent=4)

    print("Street food content generated successfully!")
