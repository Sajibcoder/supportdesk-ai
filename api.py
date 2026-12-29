import os

from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from src.graph import graph

load_dotenv()
app = FastAPI(title="SupportDesk AI")


class Query(BaseModel):
    question: str = Field(min_length=1, max_length=2000)


@app.post("/chat")
def chat(q: Query, x_api_key: str = Header(default="")):
    if not os.getenv("API_KEY") or x_api_key != os.getenv("API_KEY"):
        raise HTTPException(401, "Invalid API key")
    result = graph.invoke({"question": q.question})
    return {"answer": result["answer"], "source": result["source"]}
