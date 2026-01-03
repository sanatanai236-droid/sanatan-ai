from fastapi import FastAPI
from pydantic import BaseModel
from sanatan_ai_rag import ask_sanatan

app = FastAPI(
    title="Sanatan AI API",
    description="Scripture-grounded Sanatan Dharma AI",
    version="1.0"
)

# --------- Models ---------

class AskRequest(BaseModel):
    question: str

class AskResponse(BaseModel):
    answer: str


# --------- Routes ---------

@app.get("/health")
def health():
    return {"status": "ok", "service": "Sanatan AI"}


@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    answer = ask_sanatan(req.question)
    return {"answer": answer}
