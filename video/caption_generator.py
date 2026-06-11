import json

def get_caption_text():

    with open(
        "output/scripts/script.json",
        "r",
        encoding="utf-8"
    ) as f:

        data = json.load(f)

    return data["title"]