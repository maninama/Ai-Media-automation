import json

from llm.script_generator import generate_script

data = generate_script(
    "Shah Rukh Khan"
)

print(data)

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