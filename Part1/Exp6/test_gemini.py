import os
from dotenv import load_dotenv
from google import genai

load_dotenv()  # read the API key from the .env file

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents="Explain Deep Learning in 30 words.",
)

print(response.text)