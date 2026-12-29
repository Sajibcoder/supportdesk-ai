from src import llm
from src.tools.faq import load_faq

PROMPT = """You are a polite support agent. Answer ONLY from the FAQ below.
Reply in the customer's language. If the FAQ does not contain the answer,
reply exactly NOT_FOUND.

FAQ:
{faq}"""


def answer(state):
    reply = llm.ask(PROMPT.format(faq=load_faq()), state["question"])
    if "NOT_FOUND" in reply:
        return {"answer": "", "source": "faq"}
    return {"answer": reply, "source": "faq"}
