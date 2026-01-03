import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")
print("DEBUG API KEY:", api_key[:10] if api_key else "NOT FOUND")

if not api_key:
    raise RuntimeError("ANTHROPIC_API_KEY load nahi hui")

client = Anthropic(api_key=api_key)

goal = input("Goal kya hai? ")

response = client.messages.create(
    model="claude-3-haiku-20240307",
    max_tokens=600,
    messages=[
        {
            "role": "user",
            "content": f"Goal: {goal}\nStep-by-step plan banao."
        }
    ]
)

print("\n=== Claude Output ===\n")
print(response.content[0].text)
