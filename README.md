# SupportDesk AI
Customer support agent: FAQ answers, web search for general questions, human handoff.

```
classify -> company -> FAQ ----not found----> handoff
         -> general -> web search --fail----> handoff
         -> human ------------------------->  handoff
```

## Run
    uv sync
    cp .env.example .env        # add your keys
    uv run pytest
    uv run streamlit run app.py
    uv run uvicorn api:app --reload   # docs at http://127.0.0.1:8000/docs

## Limits
Demo FAQ, no chat memory between questions, tickets are saved to a local file.
