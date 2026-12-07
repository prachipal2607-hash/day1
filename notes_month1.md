# Month 1: Comparing two models at three temperatures

**Question used:** "Give me a name for a pet goldfish."
**Models:** gpt-oss-120b (large) and gpt-oss-20b (small), via Groq
**Temperatures:** 0, 0.7, 1.5
**Method:** 5 runs per setting, measuring total tokens used.

## Results

| Model | Temp | Average tokens | Min to max |
|---|---|---|---|
| 120b | 0 | 222 | 222 to 222 |
| 120b | 0.7 | 252 | 237 to 290 |
| 120b | 1.5 | 284 | 228 to 339 |
| 20b | 0 | 333 | 333 to 333 |
| 20b | 0.7 | 425 | 304 to 543 |
| 20b | 1.5 | 359 | 176 to 579 |

## What I found
- At temperature 0, both models gave the same token count on all 5 runs.
- As temperature rose, results varied more. This was clearest for 20b,
  where the range at 1.5 was 176 to 579 tokens.
- 120b used fewer tokens than 20b at every temperature.
- Both models often suggested the same names (Bubbles, Goldie).

## What I got wrong
- From one run per setting I predicted that 20b's tokens fell steadily as
  temperature rose. With 5 runs, that pattern disappeared. One run was noise.

## Limits of this experiment
- Only 5 runs per setting, and one simple question.
- I measured tokens, not price. Cost depends on the price per token too.
- I don't know why 20b writes longer answers. That would need more tests.

## Next
- Try a question with a right answer, like a maths problem, and check
  accuracy as well as length.