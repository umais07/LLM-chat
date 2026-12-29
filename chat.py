from llm import ask, cost
from prompts import ROLES

names = list(ROLES)
for i, name in enumerate(names, 1):
    print(f"{i}. {name}")
choice = input("Pick a role (1-3): ").strip()
role = names[int(choice) - 1] if choice in ("1", "2", "3") else names[0]

history, total = [], 0.0
print(f"\n{role} ready. Type 'reset' to clear memory or 'quit' to exit.")
while True:
    user = input("\nYou: ").strip()
    if user.lower() == "quit":
        break
    if user.lower() == "reset":
        history = []
        continue
    if not user:
        continue
    message = {"role": "user", "content": user}
    try:
        reply, usage = ask(ROLES[role], history + [message])
    except Exception as e:
        print("Error:", e)
        continue
    history += [message, {"role": "assistant", "content": reply}]
    spent = cost(usage.prompt_tokens, usage.completion_tokens)
    total += spent
    print(f"\nBot: {reply}")
    print(f"[in {usage.prompt_tokens}, out {usage.completion_tokens}, ${spent:.6f}, total ${total:.6f}]")
