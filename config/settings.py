from dotenv import load_dotenv
import os

load_dotenv()

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
PEXELS_API_KEY= os.getenv("PEXELS_API_KEY")