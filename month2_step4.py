import time
import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "openai/gpt-oss-120b"

# 1. The real function (the "filing cabinet")
def get_order_status(order_id):
    orders = {"A101": "Shipped", "A102": "Processing", "A103": "Delivered"}
    return orders.get(order_id, "Order not found")

# 2. A description of it for the AI (the AI can't see your code)
tools = [{
    "type": "function",
    "function": {
        "name": "get_order_status",
        "description": "Look up the status of an order by its order id",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {"type": "string", "description": "The order id, like A101"}
            },
            "required": ["order_id"],
        },
    },
}]

def ask(question):
    messages = [{"role": "user", "content": question}]
    total_tokens = 0
    start = time.time()

    for _ in range(5):
        response = client.chat.completions.create(
            model=MODEL, messages=messages, tools=tools, temperature=0
        )
        total_tokens += response.usage.total_tokens
        message = response.choices[0].message

        if not message.tool_calls:
            break

        messages.append(message)
        for tool_call in message.tool_calls:
            try:
                args = json.loads(tool_call.function.arguments)
                result = get_order_status(args["order_id"])
            except Exception as e:
                result = f"Error: {e}"
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result,
            })

    seconds = time.time() - start
    print(f"[log] {seconds:.2f}s | {total_tokens} tokens")
    return message.content

    total_tokens +=response.usage.total_tokens
    message=response.choices[0].message

    if message.tool_calls:
        messages.append(message)
        for tool_call in message.tool_calls:
            try:
                args= json.loads(tools_call.function.arguments)
                result=get_order_status(args["order_id"])
            except Exception as e:
                result = f"Error:{e}"
            messages.append({
                "role":"tool",
                "tool_call_id": tool_call.id,
                "content":result,
            })        
    response = client.chat.completions.create(
            model=MODEL, messages=messages, tools=tools, temperature=0
        )
    total_tokens += response.usage.total_tokens
    message = response.choices[0].message

    seconds = time.time() - start
    print(f"[log] {seconds:.2f}s | {total_tokens} tokens")
    return message.content


print(ask("Where is my order A101?"))
print(ask("What is the capital of France?"))
