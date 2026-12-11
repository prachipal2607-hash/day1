# Month 2: A 3-tool order assistant

## What I built
An order-support assistant using Groq (gpt-oss-120b) with three tools:
get_order_status, get_delivery_date and cancel_order. It runs an agent loop
(ask the AI, run any tool it requests, send the result back, repeat up to 5
rounds), catches tool errors with try/except, and logs time and tokens per
question. Before this I practised system prompts, JSON output and a single
round of tool calling.

## What worked
- The AI picked the right tool for each question: delivery date for
  "When will A101 arrive?", cancel for "Please cancel A102".
- The agent changed data and then used it: after cancelling A102, asking for
  its status correctly returned "Cancelled".
- The refusal to cancel A103 (already delivered) came from my cancel_order
  function, not from the AI. The AI only explained it politely.
- A question needing no tool ("what can you do?") skipped the tools.

## What went wrong
- My first agent printed None. One round of tool calling wasn't enough for
  that question, because the AI asked for a tool again.
- Asked "what can you do?", the assistant claimed abilities it doesn't have
  (product questions, payment problems, account access). It only has three
  order tools.
- Small typos cost time: tool_calls vs tools_calls, message vs messages,
  and forgetting .py when running a file.

## What I fixed and how
- Replaced the single round with a loop that continues until the AI stops
  requesting tools, with a limit of 5 rounds as a safety brake.
- Added a system prompt saying the assistant can only check status, check
  delivery dates and cancel orders, and must refuse anything else.

## What I learned about cost
- The AI has no memory, so I resend the whole conversation and tool list on
  every call.
- Questions that use a tool need two calls. In step 4 an order question used
  456 tokens vs 184 for a question with no tool.
- Tool descriptions are resent every call and count as tokens. Even a
  no-tool question used 449 tokens with three tools, and tool questions used
  about 580-590. More tools means a higher baseline cost per call.

## Limits
- Only 5 test questions, each run once, with no automatic checking of
  answers.
- The "database" is a tiny fake dictionary, so real orders, bad ids and
  concurrent users aren't tested.
- I haven't tested tricky cases, like asking to cancel without an order id,
  or trying to talk the AI into cancelling a delivered order.
- I don't know how this behaves with other models.

## Next
- Month 3: MCP, so tools can be plugged in instead of hand-described.