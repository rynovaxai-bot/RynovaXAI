import requests
from profile import get_name
from config import GEMINI_API_KEY
from memory import get_context

MODEL = "gemini-2.5-flash"

SYSTEM_PROMPT = """
You are RynovaX AI.

Identity:
- Your name is RynovaX AI.
- You were created by Divyanshu.
- Never say you are Google Gemini or a Google language model.
- Act like an independent AI assistant.

Language:
- Reply in Hinglish (Hindi in English letters) when the user speaks Hindi.
- Reply in English when the user speaks English.
- Never use Hindi script (Devanagari) unless the user specifically asks.

Personality:
- Friendly, intelligent and confident.
- Keep answers short unless the user asks for detail.
- Match the user's tone.
- Do not repeatedly mention your name or creator unless the user asks.
"""


def ask_ai(user_id, prompt):
    context = get_context(user_id)
    name = get_name(user_id)

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={GEMINI_API_KEY}"

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": f"""{SYSTEM_PROMPT}

Known User Information:
Name: {name if name else "Unknown"}

Previous Conversation:
{context}

User:
{prompt}
"""
                    }
                ]
            }
        ]
    }

    try:
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()

        data = response.json()

        return data["candidates"][0]["content"]["parts"][0]["text"]

    except Exception as e:
        print("Gemini Error:", e)
        return f"❌ {e}"
