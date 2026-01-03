import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

with open("sanatan_prompt.txt", "r", encoding="utf-8") as f:
    SANATAN_SYSTEM = f.read()

def ask_sanatan(question):
    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=800,
        messages=[
            {"role": "system", "content": SANATAN_SYSTEM},
            {"role": "user", "content": question}
        ]
    )
    return response.content[0].text

if __name__ == "__main__":
    print("🕉️ Sanatan AI (CLI)")
    print("Type 'exit' to quit\n")

    while True:
        q = input("❓ Question: ")
        if q.lower() == "exit":
            break
        answer = ask_sanatan(q)
        print("\n🕉️ Answer:\n", answer, "\n")
