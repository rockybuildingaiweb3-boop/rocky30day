"""Local example only. Start with this health probe, then create your own app.py."""
from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="RefundLab | example")


class Question(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    question: str = Field(min_length=1, max_length=300)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/echo")
def echo(body: Question):
    return {"characters": len(body.question)}
