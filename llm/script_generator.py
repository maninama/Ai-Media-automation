import json
import os

from llm.mistral_client import generate_content


def generate_script(topic):

    with open(
        "output/research/research.json",
        "r",
        encoding="utf-8"
    ) as f:

        research = json.load(f)

    prompt = f"""
You are an expert YouTube Shorts writer.

TOPIC:
{topic}

RESEARCH DATA:
{json.dumps(research, indent=2)}

Rules:

1. Use ONLY the research data.
2. Do NOT invent facts.
3. Create a viral 45-60 second YouTube Shorts script.
4. Hook must grab attention instantly.
5. Story must be chronological.
6. Fact should be surprising.
7. CTA should be short and engaging.

IMPORTANT:

- scene_text = narration/story.
- scene_visual = search keywords for stock media.
- scene_visual must be ONLY 3-8 words.
- scene_visual must NOT be a sentence.
- scene_visual must NOT contain celebrity names.
- scene_visual should work well on Pexels.

Examples:

young actor television studio
movie set cameras crew
award ceremony cheering crowd
artificial intelligence robot
space galaxy stars
business team meeting

Return ONLY valid JSON.

Format:

{{
    "title": "",
    "hook": "",

    "scene_1_text": "",
    "scene_1_visual": "",

    "scene_2_text": "",
    "scene_2_visual": "",

    "scene_3_text": "",
    "scene_3_visual": "",

    "fact": "",
    "cta": "",
    "hashtags": []
}}

Do not use markdown.
Do not add explanations.
"""

    response = generate_content(prompt)

    print("\n===== RAW RESPONSE =====")
    print(response)
    print("========================\n")

    response = (
        response
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )

    data = json.loads(response)

    os.makedirs(
        "output/scripts",
        exist_ok=True
    )

    with open(
        "output/scripts/script.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )

    print("Script Saved Successfully")

    return data