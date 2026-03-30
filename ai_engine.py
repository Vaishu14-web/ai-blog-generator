import requests
import random
import time

API_KEY = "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"

URL = "https://integrate.api.nvidia.com/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

MODELS = ["meta/llama3-70b-instruct"]

STYLES = [
    "storytelling blog",
    "technical explanation",
    "simple beginner guide",
    "professional article",
    "conversational blog",
    "case-study explanation"
]

REWRITE_STYLES = [
    "Rewrite like a casual human conversation",
    "Rewrite like a beginner-friendly guide",
    "Rewrite like a professional magazine article",
    "Rewrite like a storytelling blog",
    "Rewrite in completely different tone and vocabulary"
]

# ================= API =================
def _call_nvidia(prompt):
    payload = {
        "model": random.choice(MODELS),
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 1.4,   # 🔥 MORE RANDOMNESS
        "max_tokens": 1500
    }

    try:
        response = requests.post(URL, headers=HEADERS, json=payload)

        data = response.json()

        if "choices" in data:
            return data["choices"][0]["message"]["content"]

    except Exception as e:
        print("API ERROR:", e)

    return ""


# ================= STRONG REWRITE =================
def _rewrite_blog(text):
    style = random.choice(REWRITE_STYLES)

    prompt = f"""
{style}

IMPORTANT:
- Change sentence structure COMPLETELY
- Use totally different vocabulary
- Make it sound like written by another person
- Do NOT reuse phrases

Content:
{text}
"""

    return _call_nvidia(prompt)


# ================= MAIN =================
def generate_blog(keyword, tone=None):
    print(f"\n[START] Generating blog for: {keyword}")

    style = random.choice(STYLES)

    prompt = f"""
Write a completely unique blog on "{keyword}".

- Minimum 1000 words
- Style: {style}
- Use real-world examples
- Avoid repetition
- Make it human-like
"""

    # 🔥 STEP 1: Base blog
    blog = _call_nvidia(prompt)

    if not blog:
        return f"{keyword} is an important concept in modern industries."

    # 🔥 STEP 2: Rewrite 1
    rewrite1 = _rewrite_blog(blog)

    # 🔥 STEP 3: Rewrite 2 (GAME CHANGER)
    rewrite2 = _rewrite_blog(rewrite1 if rewrite1 else blog)

    print("[SUCCESS] Double rewritten blog 🚀")

    return rewrite2 if rewrite2 else blog