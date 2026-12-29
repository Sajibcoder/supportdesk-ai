from src import llm
from src.graph import graph
from src.nodes import handoff


def run(monkeypatch, tmp_path, replies):
    it = iter(replies)
    monkeypatch.setattr(llm, "ask", lambda *a: next(it))
    monkeypatch.setattr(handoff, "TICKETS", tmp_path / "t.jsonl")
    return graph.invoke({"question": "test"})


def test_faq(monkeypatch, tmp_path):
    assert run(monkeypatch, tmp_path, ["company", "7 days"])["source"] == "faq"


def test_unknown_goes_to_human(monkeypatch, tmp_path):
    assert run(monkeypatch, tmp_path, ["company", "NOT_FOUND"])["source"] == "human"


def test_complaint(monkeypatch, tmp_path):
    assert run(monkeypatch, tmp_path, ["human"])["source"] == "human"
