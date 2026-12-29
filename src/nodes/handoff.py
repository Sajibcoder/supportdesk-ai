import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

TICKETS = Path("tickets.jsonl")


def handoff(state):
    ticket = uuid.uuid4().hex[:8]
    row = {"id": ticket, "question": state["question"],
           "time": datetime.now(timezone.utc).isoformat()}
    with TICKETS.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return {"answer": f"I have passed this to our team. Your ticket ID is {ticket}.",
            "source": "human"}
