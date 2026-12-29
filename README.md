# LLM chat with memory

## Setup
1. Install Python 3.10+ (tick "Add to PATH" on Windows), VS Code and its Python extension.
2. Open this folder in VS Code, then open a terminal.
3. `python -m venv .venv`
4. Activate: `.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (macOS/Linux)
5. `pip install -r requirements.txt`
6. Create a key at console.groq.com, copy `.env.example` to `.env`, and paste the key.

If PowerShell blocks activation: `Set-ExecutionPolicy -Scope Process RemoteSigned`

## Run
- `python chat.py`: terminal chat
- `streamlit run app.py`: web UI
- `python compare.py`: prompting comparison

## Concepts
- **Token:** a chunk of text, roughly 4 English characters. Urdu and code often use more tokens per character.
- **Context window:** the most tokens the model can handle in one call (prompt and reply together). gpt-oss-20b: 131,072.
- **Temperature:** randomness. Near 0 is steady and suits classification; higher is more varied and suits brainstorming. 0 does not guarantee correct or identical answers.
- **Pricing:** input x input rate + output x output rate, per 1M tokens. At $0.17 / $0.36, 1,000 in and 500 out costs $0.00035.
- **Memory:** the API is stateless. We resend history each turn, so input cost grows as the chat grows. `trim()` drops old turns.

## Prompting comparison
| Style | Score | Tokens in / out | Cost | What I noticed |
|---|---|---|---|---|
| Zero-shot | | | | |
| Few-shot | | | | |
| Step-by-step | | | | |

Note: step-by-step also gets the refund rule, and few-shot shows it by example, so zero-shot is the bare baseline.
gpt-oss already reasons internally, so the gap may be small. Six tickets is a tiny test; add more.
