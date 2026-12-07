import os
import statistics
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client= Groq(api_key=os.getenv("GROQ_API_KEY"))

question = " GIVE ME A NAME FOR A PET GOLDFISH."
models = ["openai/gpt-oss-120b","openai/gpt-oss-20b"]

for model in models:
    for temp in [0, 0.7, 1.5]:
        token_list = []
        for i in range(5):
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": question}],
                temperature=temp,
            )
            token_list.append(response.usage.total_tokens)
        avg = statistics.mean(token_list)
        print(f"[{model}] temp={temp} | tokens each run: {token_list} | average: {avg:.0f}")