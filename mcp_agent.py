import asyncio
import json
import os
import sys
from dotenv import load_dotenv
from groq import Groq
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()
client =Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL="openai/gpt-oss-120b"

SYSTEM = (
    "You are a helpful assistant. Use your tools to answer questions. "
    "If a question needs something your tools cannot do, say you can't help with that."
)
async def ask(session,tools,question):
    messages=[
        {"role":"system","content":SYSTEM},
        {"role":"user","content":question},
    ]
    for _ in range(5):
      response = client.chat.completions.create(
         model=MODEL,messages=messages,tools=tools,temperature=0
      )
      message = response.choices[0].message
      if not message.tool_calls:
            break

      messages.append(message)
      for tool_call in message.tool_calls:
            try:
                args = json.loads(tool_call.function.arguments)
                result = await session.call_tool(tool_call.function.name, args)
                text = result.content[0].text
            except Exception as e:
                text = f"Error: {e}"
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": text,
            })
    return message.content


async def main():
    params = StdioServerParameters(command=sys.executable, args=["order_server.py"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            mcp_tools = await session.list_tools()
            tools = [
                {
                    "type": "function",
                    "function": {
                        "name": t.name,
                        "description": t.description,
                        "parameters": t.inputSchema,
                    },
                }
                for t in mcp_tools.tools
            ]

            print(await ask(session, tools, "How many public repos does octocat have on GitHub?"))
            print(await ask(session, tools, "What is the status of order A101?"))
            print(await ask(session, tools, "How many repos does the user nosuchuser-zzz-98765 have?"))
            print(await ask(session, tools, "How many public repos does prachipal2607-hash have on GitHub?"))


asyncio.run(main())     