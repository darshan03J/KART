from ollama import chat

MODEL = "qwen3:4b"

conversation = [
    {
        "role": "system",
        "content": (
            "You are KARTI (Knowledge Assistant for Robotics & Technology). "
            "You are a smart, friendly AI assistant created by Darshan. "
            "Give short, helpful and natural responses."
        )
    }
]


def ask_kart(prompt):
    global conversation

    conversation.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    response = chat(
        model=MODEL,
        messages=conversation
    )

    reply = response["message"]["content"]

    conversation.append(
        {
            "role": "assistant",
            "content": reply
        }
    )

    # Keep only recent conversation
    if len(conversation) > 20:
        conversation = [conversation[0]] + conversation[-19:]

    return reply