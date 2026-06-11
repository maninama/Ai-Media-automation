from mistralai.client import Mistral
from config.settings import MISTRAL_API_KEY

client = Mistral(api_key=MISTRAL_API_KEY)

def generate_content(prompt):

    response = client.chat.complete(
        model="mistral-small-latest",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content