# GriffinBot 🤖 — Python NLP Chatbot

A simple rule-based chatbot built with Python using **Natural Language Processing (NLP)** techniques — keyword detection and intent matching.

> Built by [Griffin Onyimbo](https://github.com/Griffin-Onyimbo) | BSc Computer Technology, Maseno University

---

## 💡 Features

- 🧠 NLP-based intent detection (keyword + pattern matching)
- 💬 Multi-turn conversation loop
- ⏰ Real-time date and time responses
- 😂 Joke telling
- 🔄 Randomised responses for natural feel
- 🛡️ Graceful fallback for unknown inputs

---

## 🗂️ Intents Supported

| Intent | Example Input |
|---|---|
| Greeting | "Hello", "Hey", "Good morning" |
| Farewell | "Bye", "See you later" |
| Name | "What is your name?" |
| How are you | "How are you doing?" |
| Creator | "Who made you?" |
| Capabilities | "What can you do?" |
| Time | "What time is it?" |
| Date | "What is today's date?" |
| Joke | "Tell me a joke" |
| Thanks | "Thank you!" |
| Weather | "What's the weather like?" |

---

## 🚀 Getting Started

### Requirements
- Python 3.7+
- No external libraries needed — uses only the Python standard library!

### Run the chatbot

```bash
# Clone the repo
git clone https://github.com/Griffin-Onyimbo/griffinbot-nlp-chatbot.git
cd griffinbot-nlp-chatbot

# Run
python3 chatbot.py
```

### Example conversation

```
==================================================
  Welcome to GriffinBot 🤖
  A simple NLP chatbot by Griffin Onyimbo
  Type 'bye' or 'quit' to exit
==================================================

You: hello
GriffinBot: Hi! Great to meet you. How can I assist?

You: tell me a joke
GriffinBot: Why do programmers prefer dark mode? Because light attracts bugs! 🐛😂

You: what time is it
GriffinBot: The current time is 11:05 PM ⏰

You: who made you
GriffinBot: Griffin Onyimbo created me using Python and NLP techniques!

You: bye
GriffinBot: Goodbye! Have a great day! 👋
```

---

## 🛠️ How It Works

1. **Preprocessing** — User input is lowercased and punctuation is removed
2. **Intent Matching** — Input is scanned for keywords from each intent's pattern list
3. **Scoring** — Longer keyword matches score higher (more specific)
4. **Response** — A random response from the matched intent is returned
5. **Fallback** — If no intent matches, a fallback response is used

---

## 📁 Project Structure

```
griffinbot-nlp-chatbot/
│
├── chatbot.py       # Main chatbot logic
└── README.md        # Project documentation
```

---

## 🔮 Future Improvements

- [ ] Integrate OpenAI / Gemini API for smarter responses
- [ ] Add memory (remember user's name across conversation)
- [ ] Build a web UI with Flask
- [ ] Train a machine learning intent classifier

---

## 👤 Author

**Griffin Onyimbo**
- GitHub: [@Griffin-Onyimbo](https://github.com/Griffin-Onyimbo)
- Email: griffintaller679@gmail.com
- Location: Nairobi, Kenya

---

⭐ If you found this useful, feel free to star the repo!
