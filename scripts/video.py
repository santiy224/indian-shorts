import os
import requests
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "output"
WORK.mkdir(exist_ok=True)

API_KEY = os.getenv("PIXABAY_API_KEY")

def get_food_video():
    if not API_KEY:
        raise ValueError("PIXABAY_API_KEY missing")

    topics = [
        "Indian street food",
        "Pani puri",
        "Momos cooking",
        "Pav bhaji",
        "Indian chaat",
        "Jalebi making",
        "Indian food stall"
    ]

    topic = random.choice(topics)

    url = "https://pixabay.com/api/videos/"

    params = {
        "key": API_KEY,
        "q": topic,
        "per_page": 20,
        "safesearch": "true"
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    videos = response.json().get("hits", [])

    if not videos:
        raise Exception("Pixabay par video nahi mila")

    video = random.choice(videos)
    video_url = video["videos"]["medium"]["url"]

    file_path = WORK / "food_video.mp4"

    result = requests.get(video_url, timeout=60)
    result.raise_for_status()

    file_path.write_bytes(result.content)

    print("Food video downloaded:", file_path)

    return file_path


if __name__ == "__main__":
    get_food_video()
