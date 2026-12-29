"""Same task, three prompting styles, scored against known answers."""
from llm import ask, cost

TESTS = [
    ("I was charged twice this month.", "billing"),
    ("The app crashes when I open a photo.", "bug"),
    ("Please add a dark mode.", "feature"),
    ("I paid for Pro but it still says 100 note limit.", "billing"),
    ("It would be great if search didn't freeze my phone.", "bug"),
    ("Can I get my money back? Sync never works.", "billing"),
]
TASK = "Classify the support ticket as billing, bug or feature. "
RULE = "A refund or payment problem is billing, even if a bug caused it. "

STYLES = {
    "zero-shot": TASK + "Reply with the label only.",
    "few-shot": TASK + """Reply with the label only.
Ticket: My card was declined. -> billing
Ticket: Login button does nothing. -> bug
Ticket: Can you support Urdu? -> feature
Ticket: Refund me, the app keeps crashing. -> billing""",
    "step-by-step": TASK + RULE + "Think step by step, briefly. End with 'Label: <label>'.",
}

for style, system in STYLES.items():
    correct, tokens_in, tokens_out = 0, 0, 0
    print(f"\n== {style} ==")
    for ticket, expected in TESTS:
        reply, u = ask(system, [{"role": "user", "content": "Ticket: " + ticket}], temperature=0)
        answer = reply.lower().split("label:")[-1].strip(" .*\n")
        correct += answer == expected
        tokens_in += u.prompt_tokens
        tokens_out += u.completion_tokens
        print(f"{ticket[:45]:45} expected {expected:8} got {answer[:20]}")
    print(f"Score {correct}/{len(TESTS)}, tokens {tokens_in} in / {tokens_out} out, ${cost(tokens_in, tokens_out):.6f}")
