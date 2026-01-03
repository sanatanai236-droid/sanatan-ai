import os
from dotenv import load_dotenv
from anthropic import Anthropic
from sanatan_retriever import retrieve_scriptures

load_dotenv()

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SANATAN_SYSTEM = """
You are Sanatan AI.

Rules:
- Answer ONLY from provided scriptures.
- Explain philosophical meaning (tattva).
- Cite source, chapter, and verse.
- If context is insufficient, say so clearly.
- No modern self-help language.
"""

def ask_sanatan(question: str):
    passages = retrieve_scriptures(question, k=5)

    if not passages:
        return "I could not find relevant scripture passages for this question."

    context = "\n\n".join(
        f"{p['source']} {p['chapter']}:{p['verse']}\n{p['text']}"
        for p in passages
    )

    response = client.messages.create(
        model="claude-3-haiku-20240307",
        system=SANATAN_SYSTEM,   # ✅ CORRECT PLACE
        max_tokens=900,
        messages=[
            {
                "role": "user",
                "content": f"""
Question:
{question}

Scriptures:
{context}

Answer strictly based on the scriptures above:
"""
            }
        ]
    )

    return response.content[0].text


if __name__ == "__main__":
    print("🕉️ Sanatan AI (RAG Mode)")
    while True:
        q = input("\n❓ Question (or 'exit'): ")
        if q.lower() in ["exit", "quit"]:
            break
        print("\n🕉️ Answer:\n")
        print(ask_sanatan(q))
