# =============================================================================
# responses.py — Chatbot Response Data
# =============================================================================
# This file stores all the pre-defined responses, jokes, quotes, and
# keyword-to-response mappings used by the chatbot engine.
#
# Keeping data separate from logic makes the code cleaner and easier
# to update without changing the main logic files.
#
# Structure:
#   - JOKES            : List of funny programming jokes
#   - MOTIVATIONAL_QUOTES : List of inspirational quotes
#   - RESPONSES        : Dictionary mapping keywords to response lists
#   - FALLBACK_RESPONSES  : Responses for unknown/unmatched inputs
# =============================================================================

import random

# ---------------------------------------------------------------------------
# JOKES LIST — Pool of light-hearted jokes the bot randomly picks from
# ---------------------------------------------------------------------------
JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
    "Why did the Python programmer go broke? Because he kept using 'float'! 💸",
    "What's a computer's favorite snack? Microchips! 🍟",
    "Why was the math book sad? Because it had too many problems! 📚",
    "How do you comfort a JavaScript bug? You console it! 😄",
    "Why don't scientists trust atoms? Because they make up everything! ⚛️",
    "What did the ocean say to the beach? Nothing, it just waved! 🌊",
    "Why can't your nose be 12 inches long? Because then it would be a foot! 👃",
    "What do you call a fake noodle? An impasta! 🍝",
    "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads! 🍫",
    "Why do Java developers wear glasses? Because they don't C#! 👓",
    "A SQL query walks into a bar, walks up to two tables and asks... 'Can I join you?' 😄",
]

# ---------------------------------------------------------------------------
# MOTIVATIONAL QUOTES LIST — Inspiring quotes shared on demand
# ---------------------------------------------------------------------------
MOTIVATIONAL_QUOTES = [
    "💡 \"The only way to do great work is to love what you do.\" — Steve Jobs",
    "🚀 \"Code is like humor. When you have to explain it, it's bad.\" — Cory House",
    "🌟 \"First, solve the problem. Then, write the code.\" — John Johnson",
    "💪 \"The expert in anything was once a beginner.\" — Helen Hayes",
    "🔥 \"Programs must be written for people to read, and only incidentally for machines to execute.\" — Harold Abelson",
    "🎯 \"The best time to plant a tree was 20 years ago. The second best time is now.\" — Chinese Proverb",
    "✨ \"Believe you can and you're halfway there.\" — Theodore Roosevelt",
    "📚 \"An investment in knowledge pays the best interest.\" — Benjamin Franklin",
    "🦋 \"It does not matter how slowly you go as long as you do not stop.\" — Confucius",
    "⭐ \"Dream big, work hard, stay focused, and surround yourself with good people.\"",
    "🏆 \"Success is not final, failure is not fatal: it is the courage to continue that counts.\" — Churchill",
    "🌈 \"In the middle of difficulty lies opportunity.\" — Albert Einstein",
]

# ---------------------------------------------------------------------------
# RESPONSES DICTIONARY
# Maps user input keywords (lowercase) to lists of bot responses.
# The chatbot engine scans user input for these keywords and picks one.
#
# NOTE: Some keys have empty lists [] — those are handled dynamically
#       in chatbot.py (e.g., jokes, time, date, motivation).
# ---------------------------------------------------------------------------
RESPONSES = {

    # ── Greetings ──────────────────────────────────────────────────────────
    "hello": [
        "Hello! 😊 Great to see you! How can I help you today?",
        "Hey there! 👋 I'm Python AI Chatbot, your AI assistant. What's on your mind?",
        "Hi! Welcome! I'm here to chat, answer questions, or tell jokes. What do you need?",
    ],
    "hi": [
        "Hi there! 😄 How's your day going?",
        "Hello! 👋 Nice to meet you! How can I assist you?",
        "Hey! What's up? I'm all ears! 😊",
    ],
    "hey": [
        "Hey! 😎 What's up? Ready to chat!",
        "Hey there! How can I make your day better?",
    ],
    "good morning": [
        "Good Morning! ☀️ Start your day with a smile. How can I help you today?",
        "Good Morning! 🌅 Hope you have a wonderful and productive day ahead!",
    ],
    "good afternoon": [
        "Good Afternoon! 🌤️ Hope your day is going well! How can I help?",
    ],
    "good evening": [
        "Good Evening! 🌆 How was your day? Let me know if you need anything!",
    ],
    "good night": [
        "Good Night! 🌛 Sleep well and dream of great code! 😄",
        "Good Night! 💤 Rest well. See you tomorrow!",
    ],

    # ── Bot Identity ────────────────────────────────────────────────────────
    "your name": [
        "I am Python AI Chatbot 🤖 — an AI chatbot built with Python and Tkinter for a BCA final-year project!",
    ],
    "who are you": [
        "I'm Python AI Chatbot 🤖, an AI-powered chatbot created using Python. I can answer questions, tell jokes, share motivation, do math, and more!",
    ],
    "what are you": [
        "I am an AI Chatbot 🤖 built using Python and Tkinter. I was created as a BCA final-year project to demonstrate rule-based conversational AI.",
    ],
    "who made you": [
        "I was built by a talented BCA final-year student as their project! 🎓 The project uses Python, Tkinter, and rule-based AI logic.",
    ],
    "who created you": [
        "A BCA student created me as a final-year project! 💻 Built with Python 3 and Tkinter for the GUI.",
    ],

    # ── Feelings ───────────────────────────────────────────────────────────
    "how are you": [
        "I'm doing great, thanks for asking! 😊 Ready to help you with anything!",
        "Feeling fantastic! I'm an AI, so no bad days for me! 🤖✨ How about you?",
        "I'm wonderful! All systems running perfectly. How can I assist you today?",
    ],
    "how do you do": [
        "I'm doing perfectly well! 😄 Thanks for asking. How about you?",
    ],

    # ── Thank You ──────────────────────────────────────────────────────────
    "thank you": [
        "You're most welcome! 😊 It's my pleasure to help!",
        "Glad I could help! 🌟 Let me know if you need anything else!",
        "Anytime! That's what I'm here for! 💫",
    ],
    "thanks": [
        "No problem at all! 😄 Feel free to ask anything!",
        "You're welcome! 🙌 Happy to help!",
    ],

    # ── Goodbye ────────────────────────────────────────────────────────────
    "bye": [
        "Goodbye! 👋 It was great chatting with you. See you soon!",
        "Bye! 😊 Take care and have an amazing day!",
        "See you later! 🌟 Don't hesitate to come back anytime!",
    ],
    "goodbye": [
        "Goodbye! 👋 It was a pleasure chatting with you!",
        "Bye-bye! 🌈 Take care of yourself!",
    ],
    "see you": [
        "See you later! 👋 Have a wonderful time!",
    ],

    # ── Python ─────────────────────────────────────────────────────────────
    "python": [
        "🐍 Python is a high-level, interpreted, general-purpose programming language created by Guido van Rossum in 1991. "
        "It's known for its simple, readable syntax and is widely used in web development, data science, AI, automation, and more!",
        "Python is one of the most popular programming languages! 🐍 It emphasizes code readability and simplicity. "
        "It supports multiple paradigms including OOP, functional, and procedural programming.",
    ],
    "what is python": [
        "🐍 Python is a high-level, interpreted programming language known for its simplicity and readability. "
        "Created by Guido van Rossum, it's used in AI, data science, web development, automation, and much more!",
    ],

    # ── AI / Technology ────────────────────────────────────────────────────
    "artificial intelligence": [
        "🧠 Artificial Intelligence (AI) is the simulation of human intelligence in machines. "
        "AI systems can learn, reason, solve problems, and understand language. "
        "Examples include chatbots, voice assistants, recommendation systems, and self-driving cars!",
    ],
    "what is ai": [
        "🤖 AI stands for Artificial Intelligence. It refers to computer systems that can perform tasks "
        "that normally require human intelligence — like understanding language, recognizing images, "
        "making decisions, and learning from data.",
    ],
    "machine learning": [
        "📊 Machine Learning (ML) is a subset of AI where computers learn from data without being explicitly programmed. "
        "Examples: spam filters, Netflix recommendations, and image recognition!",
    ],
    "deep learning": [
        "🧠 Deep Learning is a subset of Machine Learning that uses neural networks with many layers "
        "to learn complex patterns. It powers face recognition, voice assistants, and language translation!",
    ],
    "chatbot": [
        "🤖 A chatbot is a software program that simulates human conversation. "
        "I'm a rule-based chatbot — I match your input to pre-defined keywords and respond accordingly. "
        "More advanced chatbots use AI and machine learning to understand natural language!",
    ],
    "tkinter": [
        "🖥️ Tkinter is Python's standard built-in GUI (Graphical User Interface) library. "
        "It lets you create desktop apps with windows, buttons, text boxes, and more. "
        "This very chatbot's interface was built using Tkinter!",
    ],

    # ── College / Education ────────────────────────────────────────────────
    "college": [
        "🎓 College is an exciting journey! As a BCA student, you're learning the foundations of "
        "computer science, programming, and software development. Keep working hard — great opportunities await!",
    ],
    "bca": [
        "🎓 BCA stands for Bachelor of Computer Applications! "
        "It's a 3-year undergraduate program focused on computer science and programming. "
        "Great choice for a tech career!",
    ],
    "study": [
        "📚 Consistent study is the key to success! Break your sessions into focused blocks, "
        "take notes, and practice coding daily. Try the Pomodoro technique: 25 min study, 5 min break. You've got this! 💪",
    ],
    "project": [
        "📁 This very chatbot is a BCA final-year project! 🤖 Projects help you apply what you've "
        "learned and build a portfolio. Keep building cool things!",
    ],
    "exam": [
        "📝 Exam preparation tip: Review concepts daily, practice past papers, and teach what you "
        "learn to someone else — it solidifies your understanding. Best of luck! 🍀",
    ],

    # ── Weather ────────────────────────────────────────────────────────────
    "weather": [
        "🌤️ I don't have access to real-time weather data, but you can check it on Google by "
        "searching your city name + 'weather'! For live data, I'd need an API like OpenWeatherMap.",
        "☁️ I can't fetch live weather without an internet API. Try asking Google: 'weather in [your city]' for instant results!",
    ],

    # ── Date / Time / Jokes / Motivation — handled dynamically ────────────
    "date":        [],
    "time":        [],
    "joke":        [],
    "funny":       [],
    "make me laugh":   [],
    "motivation":  [],
    "motivate me": [],
    "inspire me":  [],
    "quote":       [],

    # ── Capabilities ───────────────────────────────────────────────────────
    "what can you do": [
        "I can do a lot! 🌟 Here's what I offer:\n"
        "  🗣️  Answer your questions\n"
        "  🐍  Explain Python & AI concepts\n"
        "  😄  Tell programming jokes\n"
        "  💡  Share motivational quotes\n"
        "  🧮  Do simple math (e.g., 25 + 15)\n"
        "  📅  Tell you the current date & time\n"
        "  🎓  Answer BCA-related questions\n"
        "  💬  Have a friendly conversation!\n\n"
        "Just type anything and I'll do my best! 😊",
    ],
    "help": [
        "Sure! Here's how to use me:\n\n"
        "  • Say 'hello' to start chatting\n"
        "  • Ask 'what is Python?' or 'what is AI?'\n"
        "  • Type 'tell me a joke' for a laugh\n"
        "  • Say 'motivate me' for inspiration\n"
        "  • Ask 'what is the time?' or 'what is today's date?'\n"
        "  • Type a math expression like '15 + 25' or '100 / 4'\n"
        "  • Say 'bye' when you're done\n\n"
        "I'm here to help! 😊",
    ],
    "features": [
        "Here are my features:\n"
        "  ✅ Greeting & conversation\n"
        "  ✅ Python & AI explanations\n"
        "  ✅ Jokes & motivational quotes\n"
        "  ✅ Live date & time\n"
        "  ✅ Math calculations\n"
        "  ✅ BCA & study tips\n"
        "  ✅ Typing effect & modern UI\n"
        "  ✅ Clear chat button",
    ],
}

# ---------------------------------------------------------------------------
# FALLBACK RESPONSES — Used when no keyword matches
# ---------------------------------------------------------------------------
FALLBACK_RESPONSES = [
    "🤔 Hmm, I'm not sure about that. Could you rephrase it?",
    "I'm still learning! 😊 Could you ask me something else?",
    "That's an interesting question! I don't have an answer yet, but I'm evolving every day. 🌱",
    "I didn't quite catch that. Try asking about Python, AI, date/time, or say 'help'! 😊",
    "Oops! 🤖 I'm not trained on that yet. Ask me something else — like a joke or the time!",
    "Interesting! I'll need to learn more about that. For now, try asking something else. 😊",
]


# ---------------------------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------------------------

def get_random_joke() -> str:
    """Return a random joke from the JOKES list."""
    return random.choice(JOKES)


def get_random_quote() -> str:
    """Return a random motivational quote from MOTIVATIONAL_QUOTES list."""
    return random.choice(MOTIVATIONAL_QUOTES)


def get_fallback() -> str:
    """Return a random fallback response when the bot doesn't understand."""
    return random.choice(FALLBACK_RESPONSES)


def get_response_for_key(key: str) -> str | None:
    """
    Return a random response for a given keyword key.

    Args:
        key (str): A keyword from the RESPONSES dictionary.

    Returns:
        str | None: A random response string, or None if list is empty
                    (meaning it's handled dynamically in chatbot.py).
    """
    responses = RESPONSES.get(key, [])
    if responses:
        return random.choice(responses)
    return None  # Empty list = handled dynamically
