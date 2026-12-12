import asyncio
import os
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "output"
WORK.mkdir(exist_ok=True)

VOICE = "hi-IN-SwaraNeural"

async def create_voice(text):
    output_file = WORK / "voice.mp3"

    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE,
        rate="+0%",
        volume="+0%"
    )

    await communicate.save(str(output_file))

    print("Hindi voice created:", output_file)
    return output_file

if __name__ == "__main__":
    asyncio.run(create_voice("नमस्ते दोस्तों! आज हम चखेंगे भारत का मशहूर स्ट्रीट फूड।"))
