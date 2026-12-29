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


Note: only the step-by-step prompt states the refund rule in words. Few-shot shows it through an example, and zero-shot gets neither, so the score differences are not due to prompting style alone.
gpt-oss already reasons internally, so the gap may be small. Six tickets is a tiny test, so add more.
