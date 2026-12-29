import os
from functools import lru_cache

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


@lru_cache
def _model():
    return ChatGroq(model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"), temperature=0)


def ask(system: str, user: str) -> str:
    return _model().invoke([("system", system), ("human", user)]).content.strip()
