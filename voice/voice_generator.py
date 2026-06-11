import json
from gtts import gTTS


def generate_voice():

    with open(
        "output/scripts/script.json",
        "r",
        encoding="utf-8"
    ) as f:

        data = json.load(f)

    script_text = f"""
{data["hook"]}

{data["scene_1_text"]}

{data["scene_2_text"]}

{data["scene_3_text"]}

{data["fact"]}

{data["cta"]}
"""

    tts = gTTS(
        text=script_text,
        lang="en",
        slow=False
    )

    tts.save("output/audio/voice.mp3")

    print("Voice Generated Successfully")