import json
import os
import re


# ==========================================
# LOAD FAQ DATABASE
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FAQ_FILE = os.path.join(BASE_DIR, "faqs.json")


def load_faqs():

    try:
        with open(FAQ_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return {}

    except json.JSONDecodeError:
        return {}


# ==========================================
# TEXT PREPROCESSING
# ==========================================

def clean_text(text):

    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text


# ==========================================
# CHATBOT RESPONSE ENGINE
# ==========================================

def get_bot_response(user_input):

    if not user_input or not user_input.strip():
        return "Please enter a question so I can help you! 😊"

    faqs = load_faqs()
    message = clean_text(user_input)

    best_answer = None
    best_score = 0

    for category, data in faqs.items():

        keywords = data.get("keywords", [])

        score = 0

        for keyword in keywords:

            clean_keyword = clean_text(keyword)

            if not clean_keyword:
                continue

            # Match complete words or phrases
            pattern = r"\b" + re.escape(clean_keyword) + r"\b"

            if re.search(pattern, message):
                score += len(clean_keyword.split())

        if score > best_score:
            best_score = score
            best_answer = data.get("answer")

    if best_answer:
        return best_answer

    return """
🤔 Sorry! I couldn't find an exact answer.

You can ask me about:

📦 Order tracking
🚚 Shipping and delivery
🔄 Returns and exchanges
💰 Refunds
💳 Payment methods
❌ Order cancellation
🛍️ Products
🎁 Discounts and offers

Try asking another question!
"""


# ==========================================
# TEST CHATBOT
# ==========================================

if __name__ == "__main__":

    print("🛍️ Welcome to Picksy Chatbot!")
    print("Type 'exit' to stop the chatbot.")

    while True:

        user = input("\nYou: ")

        if user.lower().strip() == "exit":
            print("Picksy: Goodbye! Happy shopping! 💜")
            break

        response = get_bot_response(user)

        print("\nPicksy:", response)