import requests
import json
import os
import sys

API_KEY = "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"

if not API_KEY:
    print("ERROR: OPENROUTER_API_KEY not set")
    sys.exit(1)

URL = "https://openrouter.ai/api/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}

def summarize_child_behavior(conversation_messages):
    """
    Takes a list of conversation messages between child and AI bot,
    and generates a concise behavioral summary.
    
    Args:
        conversation_messages: List of dicts with 'role' and 'content' keys
    
    Returns:
        A brief summary of the child's behavior patterns
    """
    # Format the conversation for the prompt
    conversation_text = "\n".join([
        f"{msg['role'].capitalize()}: {msg['content']}" 
        for msg in conversation_messages
    ])
    
    prompt = f"""
You are a child psychology assistant analyzing a conversation between a child (age 7–12) and an AI bot.

Based on this conversation, write a brief summary (2-4 sentences) describing:
- The child's main concerns or topics discussed
- Observable behavior patterns or emotions expressed
- Any recurring themes

Keep it factual, non-judgmental, and focused on behaviors not diagnoses.

Conversation:
{conversation_text}

Provide only the summary, nothing else.
"""

    payload = {
        "model": "openai/gpt-oss-120b:free",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.3,
        "max_tokens": 200
    }

    response = requests.post(URL, headers=HEADERS, json=payload)
    data = response.json()

    # Handle API errors safely
    if "choices" not in data:
        print("API Error:")
        print(json.dumps(data, indent=2))
        sys.exit(1)

    return data["choices"][0]["message"]["content"].strip()


def generate_parent_support(child_summary):
    prompt = f"""
You are helping a parent support their child (age 7–12).

Rules:
- Do NOT repeat the child summary
- Do NOT use medical or diagnostic terms
- Do NOT output JSON
- Keep everything short, simple, and clear
- Be calm and supportive

Write:
1 short sentence describing how the child may be feeling
Up to 3 simple tips parents can try today
1 recommended parenting book
1 helpful article or reading for parents

Child behavior summary:
{child_summary}

Start your response directly.
"""

    payload = {
        "model": "openai/gpt-oss-120b:free",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.4,
        "max_tokens": 350
    }

    response = requests.post(URL, headers=HEADERS, json=payload)
    data = response.json()

    # Handle API errors safely
    if "choices" not in data:
        print("API Error:")
        print(json.dumps(data, indent=2))
        sys.exit(1)

    return data["choices"][0]["message"]["content"].strip()


# -------- Terminal interaction --------
if __name__ == "__main__":
    print("=== Parent Support AI (OpenRouter) ===\n")
    
    # Example conversation between child and AI bot
    conversation = [
        {"role": "child", "content": "I don't want to go to school tomorrow"},
        {"role": "bot", "content": "Can you tell me what's making you feel that way?"},
        {"role": "child", "content": "The kids at school always leave me out during recess"},
        {"role": "bot", "content": "That must feel really lonely. How long has this been happening?"},
        {"role": "child", "content": "Like for weeks now. They play together and I just sit alone"},
        {"role": "bot", "content": "I'm sorry you're feeling left out. Have you tried talking to any of them about joining their games?"},
        {"role": "child", "content": "I tried once but they said their game was full. Now I'm scared to ask again"},
        {"role": "bot", "content": "It takes courage to ask, and I'm proud of you for trying. What activities do you enjoy doing?"},
    ]
    
    print("Using example conversation about school social difficulties...\n")
    
    print("\n--- Generating Child Behavior Summary ---")
    summary = summarize_child_behavior(conversation)
    print(f"\nSummary: {summary}\n")
    
    print("\n--- Generating Advice for Parent ---\n")
    print(generate_parent_support(summary))
