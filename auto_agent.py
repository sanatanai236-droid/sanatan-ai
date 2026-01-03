import os
import time
from dotenv import load_dotenv
from anthropic import Anthropic

# Load API key
load_dotenv()
api_key = os.getenv("ANTHROPIC_API_KEY")

if not api_key:
    raise RuntimeError("ANTHROPIC_API_KEY not found")

client = Anthropic(api_key=api_key)

SYSTEM_PROMPT = """
You are an autonomous AI agent (Auto-Claude).

You work in a loop:
1. Think about the goal
2. Decide the next step
3. Reflect on progress
4. Continue until the goal is complete

When the goal is fully complete, respond with:
FINAL ANSWER:
<your final result>

Otherwise always respond with:
NEXT STEP:
<what you will do next>
"""

def ask_claude(messages):
    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=600,
        messages=messages
    )
    return response.content[0].text.strip()


def run_agent(goal, max_steps=6):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"GOAL: {goal}"}
    ]

    for step in range(1, max_steps + 1):
        print(f"\n🤖 STEP {step}")
        reply = ask_claude(messages)
        print(reply)

        messages.append({"role": "assistant", "content": reply})

        if reply.startswith("FINAL ANSWER"):
            print("\n✅ GOAL COMPLETED")
            break

        time.sleep(1)


if __name__ == "__main__":
    goal = input("🎯 Goal kya hai? ")
    run_agent(goal)
