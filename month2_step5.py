import time
import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "openai/gpt-oss-120b"

ORDERS = {
    "A101": {"status": "Shipped", "delivery": "12 Dec"},
    "A102": {"status": "Processing", "delivery": "15 Dec"},
    "A103": {"status": "Delivered", "delivery": "5 Dec"},
}

def get_order_status(order_id):
    order = ORDERS.get(order_id)
    return order["status"] if order else "Order not found"

def get_delivery_date(order_id):
    order = ORDERS.get(order_id)
    return order["delivery"] if order else "Order not found"

def cancel_order(order_id):
    order = ORDERS.get(order_id)
    if not order:
        return "Order not found"
    if order["status"] == "Delivered":
        return "Cannot cancel: already delivered"
    order["status"] = "Cancelled"
    return f"Order {order_id} cancelled"

TOOL_FUNCTIONS = {
    "get_order_status": get_order_status,
    "get_delivery_date": get_delivery_date,
    "cancel_order": cancel_order,
}

def make_tool(name, description):
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "The order id, like A101"}
                },
                "required": ["order_id"],
            },
        },
    }

tools = [
    make_tool("get_order_status", "Look up the current status of an order (Shipped, Processing, Delivered or Cancelled)"),
    make_tool("get_delivery_date", "Look up the expected delivery date of an order"),
    make_tool("cancel_order", "Cancel an order. Only use when the user clearly asks to cancel"),
]
    

def ask(question):
    messages = [
    {"role": "system", "content": "You are an order-support assistant. You can ONLY check order status, check delivery dates, and cancel orders using your tools. If asked about anything else, say you can't help with that. Never promise abilities you don't have."},
    {"role": "user", "content": question},
]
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
                result = TOOL_FUNCTIONS[tool_call.function.name](args["order_id"])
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


print(ask("When will order A101 arrive?"))
print(ask("Please cancel order A102."))
print(ask("What is the status of A102 now?"))
print(ask("Cancel A103."))
print(ask("Hi, what can you do?"))