import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

question = "Give me a name for a pet goldfish."

for temp in [0, 0.7, 1.5]:
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": question}],
        temperature=temp,
    )
    print(f"Temperature {temp}: {response.choices[0].message.content}")