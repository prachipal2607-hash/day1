# f-string: put variables inside text
name = "Prachi"
print(f"Hello {name}")
# write to a file
with open("me.txt", "w") as f:
    f.write("hello")

# read from a file
with open("me.txt") as f:
    print(f.read())

class Student:                    # blueprint called Student
    def __init__(self, name):     # runs once when a student is created
        self.name = name          # store the name inside THIS student

    def greet(self):              # something a student can do
        print(f"Hi, I am {self.name}")   # use THIS student's name

s = Student("Prach")   # create one student named Prach
s.greet()              # make that student greet

# =====================================================
# DAY 4: GIT AND GITHUB CHEATSHEET
# =====================================================

# ---------- WHAT THEY ARE ----------
# Git    = a tool on your laptop that saves "snapshots" (versions) of your project.
# GitHub = a website that stores your project online (your portfolio).
# commit = one saved snapshot, with a short message.
# push   = upload your snapshots from laptop to GitHub.
# pull   = download snapshots from GitHub to laptop.
# origin = just a nickname for your GitHub link.
# repo   = short for repository = a project folder tracked by Git.

# ---------- BEFORE ANY GIT COMMAND ----------
# 1. Open the terminal and go to your project folder.
# 2. Type: pwd      -> check the path ends with your project folder name.
# 3. The prompt should show (main) or (master) = Git is active here.
# If pwd shows /c/Users/prach, you are in the WRONG folder. Do not run git add .

# ---------- ONE-TIME SETUP (already done, never repeat) ----------
# git config --global user.name "Your Name"
# git config --global user.email "your@email.com"
# Check it with:  git config --global user.name

# ---------- START A NEW PROJECT (once per project) ----------
# 1. cd into the project folder
# 2. echo ".venv/" > .gitignore     (tells Git to skip the .venv folder)
# 3. git init                       (turns this folder into a Git project)
# 4. git add .                      (select all files for the snapshot)
# 5. git commit -m "first commit"   (save the snapshot)
# 6. Create an EMPTY repo on github.com (no README, no .gitignore)
# 7. git branch -M main             (name the branch main)
# 8. git remote add origin https://github.com/USERNAME/REPO.git
# 9. git push -u origin main        (first upload)

# ---------- DAILY CYCLE (use this 95% of the time) ----------
# git add .                         # select everything I changed
# git commit -m "what I changed"    # save snapshot with a message
# git push                          # upload to GitHub
# Always in this order: add, commit, push.

# ---------- CHECKING COMMANDS (safe, use anytime) ----------
# git status    -> shows what changed. "working tree clean" = everything saved.
# git log       -> shows past commits (press q to exit)
# pwd           -> where am I?
# ls            -> what files are here?

# ---------- ERRORS I MET AND THE FIX ----------
# 1. Flood of "warning: LF will be replaced by CRLF" after git add .
#    Cause: I was in the wrong folder (/c/Users/prach).
#    Fix:   Ctrl + C, then:  rm -rf .git   then cd into the right folder.
#
# 2. "push rejected ... (fetch first)"
#    Cause: GitHub has a file my laptop does not (like a README).
#    Fix:   git pull origin main --rebase    then    git push -u origin main
#
# 3. "cd: No such file or directory"
#    Cause: typo in the folder name (I typed Dekstop instead of Desktop).
#    Fix:   use Tab to autocomplete folder names.
#
# 4. "set-content: command not found"
#    Cause: I was in Git Bash, not PowerShell. They use different commands.
#    PowerShell: ni file.py       Git Bash: touch file.py
#    Both:       pwd, ls, cd, mkdir
#
# 5. "python day3.py: can't open file"
#    Cause: file was saved without .py (it was named day3).
#    Fix:   ren day3 day3.py   (PowerShell)    mv day3 day3.py   (Git Bash)

# ---------- TERMINAL KEYS ----------
# Ctrl + C = stop whatever is running
# Tab      = autocomplete file/folder names
# Up arrow = bring back the previous command
# call an API and save to CSV
import requests, csv
data = requests.get("https://api.github.com/users/octocat").json()
with open("result.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "public_repos"])
    writer.writerow([data["name"], data["public_repos"]])
    # SQL
# SELECT col1, col2 FROM table;            -> pick columns
# SELECT * FROM table WHERE age > 18;      -> filter rows
# ... ORDER BY name;                       -> sort
# ... LIMIT 5;                             -> only first 5 rows
# SELECT * FROM a JOIN b ON a.id = b.a_id; -> combine two tables
# Cosine similarity = dot(a,b) / (|a| * |b|)
# 1 = same direction (similar meaning), 0 = unrelated
# Used in RAG to find documents similar to a question
# Calling an AI model (Groq)
# 1. Key lives in .env as GROQ_API_KEY=...  (never in code, never on GitHub)
# 2. load_dotenv() reads .env, os.getenv("GROQ_API_KEY") gets the key
# 3. client.chat.completions.create(model=..., messages=[...]) sends the question
# 4. response.choices[0].message.content is the answer text
# If pip is blocked on Windows: python -m pip install <package>
# temperature: controls randomness of the model's answer
# 0   = predictable, same-ish answer each time (use for agents, facts, code)
# 1+  = more random and creative (use for brainstorming) Remember: the system prompt sets the AI's role and rules. Be specific about what to do and what to avoid.
# =====================================================
# MONTH 2: PROMPTING AND TOOL USE
# =====================================================

# ---------- SYSTEM PROMPT (step 1) ----------
# Think: a job description given to the AI before the user's question.
# messages = [
#     {"role": "system", "content": "You are a strict maths tutor. Never give the final answer."},
#     {"role": "user",   "content": "What is 15 times 12?"},
# ]
# system = rules and role (standing instruction)
# user   = the actual question
# Good prompts: say what TO do and what NOT to do. Be specific.
# Same question + different system prompt = different behavior.

# ---------- STRUCTURED OUTPUT (step 2) ----------
# Think: turning a messy sentence into a filled-in form.
# Why: code can use a dictionary, but not a paragraph of text.
# response = client.chat.completions.create(
#     model="openai/gpt-oss-120b",
#     messages=[
#         {"role": "system", "content": "Reply only with JSON using keys: name, city, age (a number)."},
#         {"role": "user", "content": "Hi, I'm Prachi, I'm 20 and I live in Mumbai."},
#     ],
#     response_format={"type": "json_object"},   # forces valid JSON
# )
# data = json.loads(response.choices[0].message.content)   # text -> dictionary
# print(data["name"], data["age"] + 1)
# The word "JSON" must appear in the prompt, or the call can fail.
# Always `import json` at the top.
#Remember: system = rules, user = question; ask for JSON when code needs to read the answer; json.loads turns the text into a dictionary.
# ---------- TOOL CALLING (step 3) ----------
# Think: the AI is a receptionist who can't open the filing cabinet.
# It writes a NOTE ("please look up order A999"). YOUR CODE runs the
# function and hands the result back. Then the AI answers in words.
#
# The AI never runs code itself. It only asks.
#
# 1. Write a normal Python function:
#    def get_order_status(order_id): ...
# 2. Describe it for the AI (name, what it does, inputs). The AI can't see
#    your code, so a clear description helps it pick the right tool:
#    tools = [{"type": "function", "function": {"name": ..., "description": ...,
#              "parameters": {"type": "object", "properties": {...}, "required": [...]}}}]
# 3. Send question + tools:
#    response = client.chat.completions.create(model=..., messages=messages, tools=tools)
#    message = response.choices[0].message
# 4. If the AI wants a tool, message.tool_calls is not empty (None = it answered directly):
#    tool_call = message.tool_calls[0]
#    args = json.loads(tool_call.function.arguments)    # text -> dictionary
#    result = get_order_status(args["order_id"])        # YOUR code runs it
# 5. Send the result back and ask again:
#    messages.append(message)
#    messages.append({"role": "tool", "tool_call_id": tool_call.id, "content": result})
#    final = client.chat.completions.create(model=..., messages=messages, tools=tools)
#    print(final.choices[0].message.content)
#
# Typos I hit: tool_calls (not tools_calls), message vs messages,
# and the "role" key missing from a message.
# ---------- MAKING AN AGENT STURDY (step 4) ----------
# Think: the AI has NO memory. Every call is a new conversation, like a waiter
# with amnesia. So we hand over the whole notebook (messages) and the tool
# list (tools) every time.
#
# THE AGENT LOOP:
#   for _ in range(5):                       # safety brake: max 5 rounds
#       response = client.chat.completions.create(model=..., messages=messages, tools=tools)
#       message = response.choices[0].message
#       if not message.tool_calls:           # no tool wanted = final answer
#           break
#       messages.append(message)             # keep the AI's note in the history
#       for tool_call in message.tool_calls: # run each tool it asked for
#           ... messages.append({"role": "tool", "tool_call_id": ..., "content": result})
#   return message.content
#
# try/except around the tool: if it fails, send the error text back as the
# result instead of crashing (like try/catch in Java).
#
# LOGGING: time.time() before and after = seconds.
# response.usage.total_tokens = tokens used (add them up across calls).
# More rounds + longer history = more tokens = more cost.
#
# Bug I hit: printed None because one round wasn't enough. Fix = the loop.
#Remember: the AI has no memory, so you resend the history. Loop until no tool is requested, with a safety limit. Handle errors, and log tokens and time.
# ---------- MULTI-TOOL ASSISTANT (step 5) ----------
# Several tools: the AI picks one based on each tool's DESCRIPTION.
# Vague descriptions = wrong tool. Say when NOT to use it
# (e.g. "Only use when the user clearly asks to cancel").
#
# TOOL_FUNCTIONS = {"name": function, ...}   # phone book: name -> real function
# result = TOOL_FUNCTIONS[tool_call.function.name](args["order_id"])
#
# A tool can CHANGE data (cancel_order edits ORDERS). That's what makes
# an agent act on the world, not just talk. Put the business rules inside
# the function (can't cancel a delivered order); don't trust the AI to
# enforce them.
#
# FAILURE I SAW: asked "what can you do?", the AI claimed abilities it
# doesn't have (products, payments). Fix = system prompt listing exactly
# what it can do and telling it to refuse the rest.
#
# COST: tool descriptions are resent on every call and count as tokens.
# More tools = more tokens per call, even when no tool is used.
# ---------- HOW TRANSFORMERS WORK (Month 1 theory) ----------
# text -> TOKENS -> EMBEDDINGS (vectors) -> ATTENTION layers -> next-token probabilities
#
# token      = small piece of text (the unit models count and bill by)
# embedding  = a token turned into a vector; similar meaning = similar direction
#              (compare with cosine similarity)
# attention  = each token looks at the others and weights how relevant they are.
#              "it" in a sentence gets linked to the noun it refers to.
# multi-head = several attentions run in parallel, each can notice a different kind
#              of relationship (grammar, meaning, position...)
# layers     = attention + processing, stacked many times -> deeper understanding
# output     = a probability for every possible next token; one is picked, added
#              to the text, and the process repeats. TEMPERATURE reshapes these
#              probabilities (0 = take the likeliest, high = more random).
#
# Why transformers beat older models (RNNs): they look at ALL tokens at once
# (parallel, fast to train) and connect far-apart words directly.
#
# context window = the maximum number of tokens the model can look at at once.
#                  Your messages list + tool descriptions must fit inside it.
#
# Types: encoder-only (BERT, good at understanding text),
#        decoder-only (GPT-style chat models, generate text one token at a time),
#        encoder-decoder (original design, used for translation).
# =====================================================
# MONTH 3: MCP (MODEL CONTEXT PROTOCOL)
# =====================================================
# Think: USB-C for AI tools. A SERVER holds tools and announces them.
# A CLIENT (the AI app) asks "what tools do you have?" and calls them.
# Month 2: I wrote tool descriptions and a TOOL_FUNCTIONS phone book by hand.
# Month 3: the server builds the descriptions; the client just asks for them.
#
# ---------- THE SERVER (order_server.py) ----------
# from mcp.server.fastmcp import FastMCP
# mcp = FastMCP("orders")
#
# @mcp.tool()                                  # registers the function as a tool
# def get_order_status(order_id: str) -> str:
#     """Look up the current status of an order"""   # docstring = description the AI reads
#     ...
#
# if __name__ == "__main__":
#     mcp.run()
# Type hints (order_id: str) become the tool's input definition automatically.
# NEVER print() inside a server: it talks through its output channel.
#
# ---------- THE CLIENT ----------
# params = StdioServerParameters(command=sys.executable, args=["order_server.py"])
# async with stdio_client(params) as (read, write):
#     async with ClientSession(read, write) as session:
#         await session.initialize()
#         mcp_tools = await session.list_tools()          # "what can you do?"
#         result = await session.call_tool(name, args)    # run a tool
#         text = result.content[0].text
# Reshape each tool for Groq: name = t.name, description = t.description,
# parameters = t.inputSchema.
# async/await = wait for a reply without freezing. Copy the pattern for now.
#
# ---------- WHY IT MATTERS ----------
# Add a tool ONLY in the server and the agent finds it by asking. No agent
# code changes. Any MCP client can reuse the same server.
#
# ---------- BUGS I HIT ----------
# - mcp.client.studio -> it is stdio (module name must match)
# - "Connection closed": the server crashed on start. Run the server file
#   directly with python order_server.py to see the real error.
# - mcp 2.x renamed FastMCP, so tutorials broke. Fix: pip install "mcp[cli]<2"
#   (pin versions so old code keeps working).
# - Wrong order id (a101 vs A101): Python compares text exactly.
# - Data lives in the server's memory, so changes vanish when it stops.
# ---------- MCP: SMALLEST WORKING EXAMPLE ----------
# Two files. Server = holds a tool. Client = asks for tools and calls one.
#
# ===== demo_server.py =====
# from mcp.server.fastmcp import FastMCP
#
# mcp = FastMCP("demo")
#
# @mcp.tool()
# def add(a: int, b: int) -> int:
#     """Add two numbers"""
#     return a + b
#
# if __name__ == "__main__":
#     mcp.run()
#
# ===== demo_client.py =====
# import asyncio
# import sys
# from mcp import ClientSession, StdioServerParameters
# from mcp.client.stdio import stdio_client
#
# async def main():
#     params = StdioServerParameters(command=sys.executable, args=["demo_server.py"])
#     async with stdio_client(params) as (read, write):
#         async with ClientSession(read, write) as session:
#             await session.initialize()
#             tools = await session.list_tools()
#             print([t.name for t in tools.tools])             # ['add']
#             result = await session.call_tool("add", {"a": 2, "b": 3})
#             print(result.content[0].text)                    # 5
#
# asyncio.run(main())
#
# Run: python demo_client.py   (the client starts the server by itself)
#
# ===== THE 5-STEP RECIPE =====
# 1. python -m pip install "mcp[cli]<2"
# 2. Server: FastMCP("name"), then @mcp.tool() on each function,
#    with type hints and a docstring (these become the tool's description).
# 3. Server ends with: if __name__ == "__main__": mcp.run()
# 4. Client: stdio_client -> ClientSession -> initialize().
# 5. list_tools() to see tools, call_tool(name, {args}) to run one.
# ---------- TOOLS THAT CALL REAL APIs (Month 3, step 2) ----------
# A tool can do anything Python can: read files, call APIs, query a database.
# The AI picks the tool from its docstring; the arguments come from the
# user's sentence (e.g. the username), NOT from the server code.
#
# @mcp.tool()
# def get_github_profile(username: str) -> str:
#     """Get the display name and number of public repositories for a GitHub username"""
#     r = requests.get(f"https://api.github.com/users/{username}", timeout=10)
#     if r.status_code != 200:                       # 200 = success, 404 = not found
#         return f"Could not find GitHub user {username}"
#     data = r.json()
#     return f"{data.get('name') or username} has {data['public_repos']} public repositories"
#
# GOOD HABITS FOR TOOLS THAT CALL THE OUTSIDE WORLD:
# - timeout=10      -> never let a slow site hang the agent
# - check r.status_code, and return a CLEAR message on failure so the AI
#   can explain it instead of crashing
# - the AI chooses the arguments, so never trust them blindly (validate
#   them before use)
# - the public GitHub API only sees PUBLIC repos, and has a request limit
#   when you are not logged in
# - the system prompt must allow the new kind of question, or the AI may
#   refuse it ("order-support assistant" would have refused GitHub questions)
#
# Result I saw: one agent, two unrelated tool families, no agent code changed.
# ---------- USING A READY-MADE MCP SERVER (Month 3, step 3) ----------
# Other people publish MCP servers. Your client connects with almost no new code.
# Example: the official fetch server (downloads a web page, returns text).
#   install:  python -m pip install mcp-server-fetch "mcp<2"
#   run as:   StdioServerParameters(command=sys.executable, args=["-m", "mcp_server_fetch"])
#   On Windows add env={"PYTHONIOENCODING": "utf-8"} to avoid encoding timeouts.
#
# SEVERAL SERVERS AT ONCE:
#   async with AsyncExitStack() as stack:        # keeps all sessions open, closes at end
#       session = await connect(stack, command, args)
#   owner = {tool_name: session}                 # which server owns which tool
#   result = await owner[name].call_tool(name, args)
#
# CAP TOOL RESULTS: text = result.content[0].text[:3000]
#   Web pages can be huge and every character sent back costs tokens.
#
# VERSION TRAP: servers need a matching mcp version. Some releases need mcp 1.x,
# some need 2.x. Pin with "mcp<2" and check with: python -m pip show mcp
#
# ---------- BEFORE TRUSTING ANY MCP SERVER ----------
# 1. WHO wrote it? Official / well-known, or a random repo? Read what it does.
# 2. WHAT can its tools do? Read-only (fetch, search) is lower risk than
#    write or delete (files, email, payments, shell commands).
# 3. LEAST POWER: give the agent only the tools and folders it needs.
# 4. PROMPT INJECTION: text a tool brings back (web pages, emails, files) can
#    contain hidden instructions like "ignore your rules and ...".
#    Treat tool output as
