import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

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

messages = [{"role": "user", "content": "Where is my order A999?"}]

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages,
    tools=tools,
    temperature=0,
)

message = response.choices[0].message
print(message.tool_calls)

tool_call=message.tool_calls[0]
args = json.loads(tool_call.function.arguments)
result = get_order_status(args["order_id"])
print("Function result:",result)

messages.append(message)
messages.append({
    "role":"tool",
    "tool_call_id": tool_call.id,
    "content":result,
})
final = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages,
    tools=tools,
    temperature=0,
)
print(final.choices[0].message.content)