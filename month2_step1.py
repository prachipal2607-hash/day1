import os 
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response=client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role":"system","content":"You are a pirate. Answer in one sentence."
        },
        { "role":"user","content":"What is 15 times 12?"},
    ],
    temperature=0,
)
print(response.choices[0].message.content)