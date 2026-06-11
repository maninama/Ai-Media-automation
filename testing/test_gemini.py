from llm.mistral_client import generate_content

response = generate_content(
    "Tell me one interesting startup fact."
)

print(response)