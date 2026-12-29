from typing import TypedDict


class State(TypedDict, total=False):
    question: str
    category: str   # company | general | human
    answer: str
    source: str     # faq | web | human
