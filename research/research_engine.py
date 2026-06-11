import json
import os

from llm.mistral_client import generate_content


def clean_response(response):

    return (
        response
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )


def fix_json(response):

    fix_prompt = f"""
You are a JSON repair expert.

Fix the JSON below.

Return ONLY valid JSON.

JSON:

{response}
"""

    fixed_response = generate_content(
        fix_prompt
    )

    return clean_response(
        fixed_response
    )


def generate_research(topic):

    prompt = f"""
You are an expert research analyst.

Research the following topic.

TOPIC:
{topic}

Return ONLY valid JSON.

Format:

{{
    "topic": "",
    "overview": "",
    "key_facts": [],
    "timeline": [],
    "important_points": []
}}

Rules:

1. Return valid JSON only.
2. No markdown.
3. No explanations.
4. No code blocks.
5. Overview should be concise.
6. key_facts should contain 5 facts.
7. timeline should contain 5 major events.
8. important_points should contain 5 important insights.
"""

    response = generate_content(
        prompt
    )

    print("\n===== RAW RESEARCH =====")
    print(response)
    print("========================\n")

    response = clean_response(
        response
    )

    try:

        data = json.loads(
            response
        )

    except Exception as e:

        print(
            f"JSON Parse Error: {e}"
        )

        print(
            "\nAttempting Auto Fix..."
        )

        try:

            fixed_response = fix_json(
                response
            )

            data = json.loads(
                fixed_response
            )

            print(
                "JSON Auto Fix Success"
            )

        except Exception as fix_error:

            print(
                f"JSON Auto Fix Failed: {fix_error}"
            )

            return None

    os.makedirs(
        "output/research",
        exist_ok=True
    )

    with open(
        "output/research/research.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )

    print(
        "Research Saved Successfully"
    )

    return data