import os
import sys
import json
import asyncio
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "scripts"))

from content import generate_content
from video import get_food_video
from voice import create_voice

def main():
    print("Desi Street Food Automation Started!")

    os.makedirs("output", exist_ok=True)

    print("Generating Hindi content...")
    content = generate_content()

    with open("output/content.json", "w", encoding="utf-8") as f:
        json.dump(content, f, ensure_ascii=False, indent=4)

    print("Downloading street food video...")
    video = get_food_video()

    print("Creating Hindi voice...")
    voice = asyncio.run(create_voice(content["script"]))

    print("Content:", content["title"])
    print("Video:", video)
    print("Voice:", voice)

    print("Automation completed successfully!")

if __name__ == "__main__":
    main()
