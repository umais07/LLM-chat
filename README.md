# LLM chat with memory

## Setup
1. Install Python 3.10+, VS Code and the VS Code Python extension. On Windows, tick "Add to PATH".
2. Open this folder in VS Code, then open a terminal.
3. Create a virtual environment:
   - Linux/macOS: `python3 -m venv .venv`
   - Windows: `python -m venv .venv`
4. Activate it:
   - Linux/macOS: `source .venv/bin/activate` (fish: `source .venv/bin/activate.fish`)
   - Windows: `.venv\Scripts\activate`
5. Install the packages: `python -m pip install -r requirements.txt`
6. Create a key at console.groq.com, copy `.env.example` to `.env`, and paste the key.

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process RemoteSigned`.

## Run
Activate the virtual environment first, in every new terminal.
- `python chat.py`: terminal chat
- `python -m streamlit run app.py`: web UI
- `python compare.py`: prompting comparison

## Troubleshooting
- `ImportError ... DEFAULT_EXCLUDED_CONTENT_TYPES`: the `starlette` package is incompatible with Streamlit. Activate `.venv` and run step 5 again.
- Error 401: check the key in `.env`.
- Error 429: rate limit reached. Wait, then retry.

## Concepts
- **Token:** a chunk of text, roughly 4 English characters. Urdu and code often use more tokens per character.
- **Context window:** the most tokens the model can handle in one call (prompt and reply together). gpt-oss-20b: 131,072.
- **Temperature:** randomness. Near 0 is steady and suits classification; higher is more varied and suits brainstorming. 0 does not guarantee correct or identical answers.
- **Pricing:** (input tokens x input rate + output tokens x output rate) / 1,000,000. Rates are per 1M tokens. At $0.17 / $0.36, 1,000 in and 500 out costs $0.00035.
- **Memory:** the API is stateless. We resend history each turn, so input cost grows as the chat grows. `trim()` drops old turns.

## Prompting comparison
**Task:** classify a support ticket as `billing`, `bug` or `feature`. Run with `python compare.py`.

**Prompts** (each ticket is then sent as `Ticket: <text>`)

Zero-shot:
```
Classify the support ticket as billing, bug or feature. Reply with the label only.
```
Few-shot:
```
Classify the support ticket as billing, bug or feature. Reply with the label only.
Ticket: My card was declined. -> billing
Ticket: Login button does nothing. -> bug
Ticket: Can you support Urdu? -> feature
Ticket: Refund me, the app keeps crashing. -> billing
```
Step-by-step:
```
Classify the support ticket as billing, bug or feature. A refund or payment problem is billing, even if a bug caused it. Think step by step, briefly. End with 'Label: <label>'.
```

**Test tickets**
| # | Ticket | Expected |
|---|---|---|
| 1 | I was charged twice this month. | billing |
| 2 | The app crashes when I open a photo. | bug |
| 3 | Please add a dark mode. | feature |
| 4 | I paid for Pro but it still says 100 note limit. | billing |
| 5 | It would be great if search didn't freeze my phone. | bug |
| 6 | Can I get my money back? Sync never works. | billing |

Tickets 4 to 6 are the harder ones: each mixes two categories or is worded like a different one.

**Method:** same model, temperature 0, one call per ticket. A ticket counts as correct only if the final label matches the expected one exactly.

**Results**
| Style | Score | Tokens in / out | Cost (USD) | What I noticed |
|---|---|---|---|---|
| Zero-shot | 5/6 | 621 / 492 | $0.000283 | Cheapest. Labelled ticket 4 (Pro note limit) as bug instead of billing. |
| Few-shot | 6/6 | 873 / 432 | $0.000304 | All correct. More input tokens, about 7% more cost than zero-shot. |
| Step-by-step | 6/6 | 765 / 702 | $0.000383 | All correct. Most output tokens, about 35% more cost than zero-shot. |

**Conclusion:** on this run, few-shot gave the best balance of accuracy and cost.

**Limitations:** this is one run on six tickets, and the styles differ by only one answer. Step-by-step was also given the refund rule in words. A larger test set and repeated runs are needed before drawing a general conclusion.
