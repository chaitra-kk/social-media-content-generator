import requests

API_URL = "https://cloud.sambanova.ai/apis"

HEADERS = {
    "Authorization": "Bearer 087e0487-e889-46ee-bad8-f8bcdfbaa9c9"
}

def generate_content(topic, platform, tone):
    prompt = f"Generate a friendly Instagram caption about {topic} with hashtags."

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 80,
            "temperature": 0.7
        }
    }

    response = requests.post(API_URL, headers=HEADERS, json=payload)

    # DEBUG: print raw response
    print("STATUS CODE:", response.status_code)
    print("RAW RESPONSE:", response.text)

    # ❌ If API failed or empty response
    if response.status_code != 200 or not response.text:
        return f"✨ {topic.capitalize()} vibes incoming! Stay tuned 💖 #Trending #SocialMedia"

    # ✅ Try parsing JSON safely
    try:
        result = response.json()
    except Exception:
        return f"✨ {topic.capitalize()} vibes incoming! Stay tuned 💖 #Trending #SocialMedia"

    # ❌ If HF returns error message
    if isinstance(result, dict) and result.get("error"):
        return f"✨ {topic.capitalize()} vibes incoming! Stay tuned 💖 #Trending #SocialMedia"

    # ✅ Normal successful response
    return result[0]["generated_text"]
