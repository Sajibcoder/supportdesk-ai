from src import llm

PROMPT = """Classify a customer message. Reply with ONE word only.
company: about our shop, orders, policies, products or delivery
general: general knowledge or how-to, not about our shop
human: complaint, angry customer, wants a person, or needs an account action"""


def classify(state):
    word = llm.ask(PROMPT, state["question"]).lower().strip(" .")
    return {"category": word if word in ("company", "general", "human") else "human"}
