from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import json
import sys
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)

API_KEY = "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"
URL = "https://openrouter.ai/api/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}

# Simple user storage (in production, use a database)
USERS = {
    "parent@example.com": {"password": "password123", "name": "Parent User"}
}

# Advice history storage (in production, use a database)
ADVICE_HISTORY = {
    "parent@example.com": []
}

# Simulated child behavior data over time (in production, collect from actual bot conversations)
CHILD_DATA_HISTORY = {
    "parent@example.com": [
        {
            "date": (datetime.now() - timedelta(days=3)).isoformat(),
            "conversation": [
                {"role": "child", "content": "I don't want to go to school tomorrow"},
                {"role": "bot", "content": "Can you tell me what's making you feel that way?"},
                {"role": "child", "content": "The kids at school always leave me out during recess"},
            ]
        },
        {
            "date": (datetime.now() - timedelta(days=2)).isoformat(),
            "conversation": [
                {"role": "child", "content": "I'm feeling sad today"},
                {"role": "bot", "content": "What's making you feel sad?"},
                {"role": "child", "content": "Nobody played with me at school again"},
            ]
        },
        {
            "date": (datetime.now() - timedelta(days=1)).isoformat(),
            "conversation": [
                {"role": "child", "content": "I had a bad dream about school"},
                {"role": "bot", "content": "Dreams can be scary. What happened in the dream?"},
                {"role": "child", "content": "All the kids were laughing at me"},
            ]
        }
    ]
}

def summarize_child_behavior(conversation_messages):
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

    if "choices" not in data:
        return None
    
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

    if "choices" not in data:
        return None
    
    return data["choices"][0]["message"]["content"].strip()


@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    
    if email in USERS and USERS[email]['password'] == password:
        return jsonify({
            'success': True,
            'user': {
                'email': email,
                'name': USERS[email]['name']
            }
        })
    
    return jsonify({'success': False, 'message': 'Invalid credentials'}), 401


@app.route('/api/generate-advice', methods=['POST'])
def generate_advice():
    data = request.json
    conversation = data.get('conversation', [])
    email = data.get('email', 'parent@example.com')
    
    if not conversation:
        # Use default example conversation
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
    
    try:
        summary = summarize_child_behavior(conversation)
        if not summary:
            return jsonify({'success': False, 'message': 'Failed to generate summary'}), 500
        
        advice = generate_parent_support(summary)
        if not advice:
            return jsonify({'success': False, 'message': 'Failed to generate advice'}), 500
        
        # Store in history
        advice_entry = {
            'date': datetime.now().isoformat(),
            'summary': summary,
            'advice': advice,
            'type': 'manual'
        }
        
        if email not in ADVICE_HISTORY:
            ADVICE_HISTORY[email] = []
        ADVICE_HISTORY[email].append(advice_entry)
        
        return jsonify({
            'success': True,
            'summary': summary,
            'advice': advice
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/generate-advice-from-recent', methods=['POST'])
def generate_advice_from_recent():
    """Generate advice based on child data collected over the last 3 days"""
    data = request.json
    email = data.get('email', 'parent@example.com')
    
    # Get last 3 days of child data
    if email not in CHILD_DATA_HISTORY:
        return jsonify({'success': False, 'message': 'No recent data available'}), 404
    
    recent_data = CHILD_DATA_HISTORY[email]
    
    # Combine all conversations from last 3 days
    all_conversations = []
    for entry in recent_data:
        all_conversations.extend(entry['conversation'])
    
    if not all_conversations:
        return jsonify({'success': False, 'message': 'No conversations in recent data'}), 404
    
    try:
        summary = summarize_child_behavior(all_conversations)
        if not summary:
            return jsonify({'success': False, 'message': 'Failed to generate summary'}), 500
        
        advice = generate_parent_support(summary)
        if not advice:
            return jsonify({'success': False, 'message': 'Failed to generate advice'}), 500
        
        # Store in history with scheduled type
        advice_entry = {
            'date': datetime.now().isoformat(),
            'summary': summary,
            'advice': advice,
            'type': 'scheduled',
            'days_analyzed': 3
        }
        
        if email not in ADVICE_HISTORY:
            ADVICE_HISTORY[email] = []
        ADVICE_HISTORY[email].append(advice_entry)
        
        return jsonify({
            'success': True,
            'summary': summary,
            'advice': advice,
            'days_analyzed': 3
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/advice-calendar', methods=['POST'])
def get_advice_calendar():
    """Get calendar view of past and upcoming advice sessions"""
    data = request.json
    email = data.get('email', 'parent@example.com')
    
    if email not in ADVICE_HISTORY:
        ADVICE_HISTORY[email] = []
    
    # Get existing advice history
    past_advice = ADVICE_HISTORY[email]
    
    # Generate upcoming scheduled dates (every 3 days)
    upcoming_dates = []
    last_advice_date = datetime.now()
    
    if past_advice:
        last_advice_date = datetime.fromisoformat(past_advice[-1]['date'])
    
    for i in range(1, 4):  # Next 3 scheduled sessions
        next_date = last_advice_date + timedelta(days=3 * i)
        upcoming_dates.append({
            'date': next_date.isoformat(),
            'status': 'scheduled',
            'type': 'auto-generated'
        })
    
    return jsonify({
        'success': True,
        'past_advice': past_advice,
        'upcoming_sessions': upcoming_dates,
        'schedule_interval_days': 3
    })


@app.route('/api/advice-history', methods=['POST'])
def get_advice_history():
    """Get all past advice for a user"""
    data = request.json
    email = data.get('email', 'parent@example.com')
    
    if email not in ADVICE_HISTORY:
        ADVICE_HISTORY[email] = []
    
    return jsonify({
        'success': True,
        'history': ADVICE_HISTORY[email]
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
