from pathlib import Path

FAQ_PATH = Path(__file__).resolve().parents[2] / "data" / "faq.md"


def load_faq() -> str:
    return FAQ_PATH.read_text(encoding="utf-8")
