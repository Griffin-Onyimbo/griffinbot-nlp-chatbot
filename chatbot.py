"""
Simple NLP Chatbot — Griffin Onyimbo
A rule-based chatbot using keyword detection and intent matching.
"""

import re
import random
from datetime import datetime

# ─────────────────────────────────────────────
#  INTENT DEFINITIONS
# ─────────────────────────────────────────────

intents = {
    "greeting": {
        "patterns": ["hello", "hi", "hey", "good morning", "good afternoon", "good evening", "howdy", "what's up"],
        "responses": [
            "Hello! 👋 How can I help you today?",
            "Hey there! What can I do for you?",
            "Hi! Great to meet you. How can I assist?"
        ]
    },
    "farewell": {
        "patterns": ["bye", "goodbye", "see you", "later", "take care", "exit", "quit"],
        "responses": [
            "Goodbye! Have a great day! 👋",
            "See you later! Take care!",
            "Bye! Feel free to chat anytime. 😊"
        ]
    },
    "name": {
        "patterns": ["what is your name", "who are you", "what are you called", "your name"],
        "responses": [
            "I'm GriffinBot 🤖 — a simple AI chatbot built by Griffin Onyimbo.",
            "My name is GriffinBot! Built with Python and NLP by Griffin Onyimbo.",
        ]
    },
    "how_are_you": {
        "patterns": ["how are you", "how do you feel", "are you okay", "how's it going"],
        "responses": [
            "I'm just a bot, but I'm doing great! Thanks for asking 😄",
            "Running smoothly! How about you?",
            "All systems go! How can I help you today?"
        ]
    },
    "creator": {
        "patterns": ["who made you", "who created you", "who built you", "who is your creator", "who programmed you"],
        "responses": [
            "I was built by Griffin Onyimbo — a BSc Computer Technology graduate from Maseno University. 🎓",
            "Griffin Onyimbo created me using Python and NLP techniques!",
        ]
    },
    "capabilities": {
        "patterns": ["what can you do", "what are your features", "help", "capabilities", "how can you help"],
        "responses": [
            "I can:\n  ✅ Answer general questions\n  ✅ Tell you the time and date\n  ✅ Have a basic conversation\n  ✅ Tell you a joke!\n\nJust type naturally and I'll do my best!",
        ]
    },
    "time": {
        "patterns": ["what time is it", "current time", "tell me the time", "what's the time"],
        "responses": ["__TIME__"]
    },
    "date": {
        "patterns": ["what is today's date", "what day is it", "today's date", "current date"],
        "responses": ["__DATE__"]
    },
    "joke": {
        "patterns": ["tell me a joke", "joke", "make me laugh", "say something funny"],
        "responses": [
            "Why do programmers prefer dark mode? Because light attracts bugs! 🐛😂",
            "Why did the developer go broke? Because he used up all his cache! 💸😄",
            "How many programmers does it take to change a light bulb? None — that's a hardware problem! 💡😂",
            "Why do Python programmers wear glasses? Because they can't C! 🐍😄"
        ]
    },
    "thanks": {
        "patterns": ["thank you", "thanks", "appreciate it", "thank you so much"],
        "responses": [
            "You're welcome! 😊",
            "Happy to help!",
            "Anytime! That's what I'm here for. 🤖"
        ]
    },
    "weather": {
        "patterns": ["weather", "is it raining", "temperature outside"],
        "responses": [
            "I don't have access to live weather data yet, but that's a great feature to add! 🌤️\nTry checking weather.com or Google for now.",
        ]
    }
}

# ─────────────────────────────────────────────
#  NLP MATCHING ENGINE
# ─────────────────────────────────────────────

def preprocess(text):
    """Lowercase and remove punctuation."""
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text.strip()

def get_intent(user_input):
    """Match user input to the best intent using keyword detection."""
    cleaned = preprocess(user_input)
    best_intent = None
    best_score = 0

    for intent_name, intent_data in intents.items():
        for pattern in intent_data["patterns"]:
            # Check if pattern is fully contained in user input
            if pattern in cleaned:
                score = len(pattern)  # Longer matches are more specific
                if score > best_score:
                    best_score = score
                    best_intent = intent_name

    return best_intent

def get_response(intent_name):
    """Return a random response for the matched intent."""
    if intent_name is None:
        fallbacks = [
            "Hmm, I'm not sure I understand. Could you rephrase that? 🤔",
            "I'm still learning! I didn't quite get that.",
            "Interesting... but I'm not sure how to respond to that yet. 😅",
            "Could you try asking that differently? I'm a simple bot for now!"
        ]
        return random.choice(fallbacks)

    response = random.choice(intents[intent_name]["responses"])

    # Handle dynamic responses
    if response == "__TIME__":
        now = datetime.now().strftime("%I:%M %p")
        return f"The current time is {now} ⏰"
    if response == "__DATE__":
        today = datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is {today} 📅"

    return response

# ─────────────────────────────────────────────
#  MAIN CHAT LOOP
# ─────────────────────────────────────────────

def chat():
    print("=" * 50)
    print("  Welcome to GriffinBot 🤖")
    print("  A simple NLP chatbot by Griffin Onyimbo")
    print("  Type 'bye' or 'quit' to exit")
    print("=" * 50)
    print()

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            # Detect exit intent directly
            if preprocess(user_input) in ["quit", "exit"]:
                print("GriffinBot: Goodbye! Have a great day! 👋")
                break

            intent = get_intent(user_input)
            response = get_response(intent)
            print(f"GriffinBot: {response}")
            print()

            # End conversation on farewell
            if intent == "farewell":
                break

        except KeyboardInterrupt:
            print("\nGriffinBot: Goodbye! 👋")
            break

if __name__ == "__main__":
    chat()
