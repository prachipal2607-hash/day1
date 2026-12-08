import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "Extract info from the user's message. Reply only with JSON using the keys: name, city, age (a number)."},
        {"role": "user", "content": "Hi, I'm Prachi, I'm 19 and I live in Mumbai."},
    ],
    response_format={"type": "json_object"},
    temperature=0,
)

text = response.choices[0].message.content
data = json.loads(text)

print(data["name"])
print(data["age"] + 1)