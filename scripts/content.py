import os
import json
import random
import requests

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash-lite"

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
    "Kachori",
    "Chole Bhature",
    "Indian Street Food"
]


def generate_content():

    if not API_KEY:
        raise ValueError("GEMINI_API_KEY GitHub Secret missing!")

    topic = random.choice(TOPICS)

    prompt = f"""
You are a professional Indian street food YouTube Shorts creator.

Create a highly engaging 30-45 second Hindi/Hinglish video
about: {topic}

Requirements:

1. Start with a powerful 3-second viral hook.
2. Use natural conversational Hindi.
3. Make the narration exciting and entertaining.
4. Include interesting food facts.
5. Avoid fake health claims.
6. End with an engaging question for viewers.
7. Create 5 short visual scenes.
8. Give English Pixabay search keywords.
9. Keep the script suitable for Indian audiences.

Return ONLY valid JSON:

{{
    "title": "Catchy Hindi title",
    "hook": "Opening hook",
    "script": "Complete Hindi voiceover script",
    "description": "Video description",
    "hashtags": [
        "#desistreetfood",
        "#indianstreetfood",
        "#foodshorts",
        "#streetfood"
    ],
    "visual_keywords": [
        "Indian street food vendor cooking",
        "close up Indian food",
        "street food preparation"
    ],
    "scenes": [
        "Opening food shot",
        "Vendor preparing food",
        "Close up cooking",
        "Final food presentation",
        "People enjoying food"
    ]
}}
"""

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/"
        f"models/{MODEL}:generateContent"
    )

    response = requests.post(
        url,
        headers={
            "x-goog-api-key": API_KEY,
            "Content-Type": "application/json"
        },
        json={
            "contents": [
                {
                    "parts": [
                        {"text": prompt}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.8,
                "responseMimeType": "application/json"
            }
        },
        timeout=60
    )

    if response.status_code != 200:
        print("GEMINI ERROR:", response.status_code)
        print("DETAILS:", response.text)
        response.raise_for_status()

    result = response.json()

    try:
        text = result["candidates"][0]["content"]["parts"][0]["text"]
        content = json.loads(text)
    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as error:
        raise ValueError(
            f"Gemini returned invalid content: {error}"
        )

    return content


if __name__ == "__main__":

    content = generate_content()

    os.makedirs("output", exist_ok=True)

    with open(
        "output/content.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            content,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("Desi Street Food content generated successfully!")
    print("TITLE:", content["title"])
