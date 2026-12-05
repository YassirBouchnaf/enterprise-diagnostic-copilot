import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
print("Key found:", api_key is not None)
print("Key length:", len(api_key) if api_key else 0)

client = Groq(api_key=api_key)

models = client.models.list()
for m in models.data:
    print(m.id)

MODEL = "openai/gpt-oss-120b"

response = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Say hello in French."}],
)

print(response.choices[0].message.content)