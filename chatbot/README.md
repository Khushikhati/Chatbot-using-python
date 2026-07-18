# Python AI Chatbot
### BCA Final Year Project | Python + Tkinter | Rule-Based AI

---

## Project Description

**Python AI Chatbot** is an intelligent, rule-based conversational AI built using Python and Tkinter.
It simulates natural human-computer interaction through a modern, visually appealing graphical user interface.

The chatbot responds to greetings, answers questions about Python/AI/BCA, performs math calculations,
tells jokes, shares motivational quotes, displays real-time date and time — all with zero internet
connection or external libraries required.

---

## Objectives

1. Build a functional AI chatbot with an attractive GUI using Python
2. Design a modern, professional dark-themed UI using Tkinter
3. Implement rule-based NLP (Natural Language Processing) via keyword matching
4. Demonstrate OOP (Object-Oriented Programming) with Python classes
5. Organize code into separate modules for clean software design
6. Showcase real-world applications of AI in conversational tools
7. Create beginner-friendly, well-commented code suitable for learning and viva

---

## Features

| Feature                  | Description                                          |
|--------------------------|------------------------------------------------------|
| Greeting & Conversation  | Hello, Hi, Good Morning, Bye, How are you, etc.      |
| Python & AI Answers      | Explains Python, AI, ML, Deep Learning, Tkinter      |
| Joke Teller              | 12+ programming jokes, random selection              |
| Motivational Quotes      | 12+ inspirational quotes on demand                   |
| Math Calculator          | Evaluates 25+15, 10*5, 100/4, 2**8, etc.             |
| Live Date                | Shows current date (Saturday, 18 July 2026)          |
| Live Time                | Shows current time (12:00:00 PM)                     |
| BCA & Study Tips         | College, study advice, project info                  |
| Dark Theme UI            | Deep-space GitHub-style dark theme                   |
| Color-coded Bubbles      | Blue = User (right), Dark card = Bot (left)          |
| Typing Indicator         | "Python AI Chatbot is typing..." before each response      |
| Placeholder Text         | Input field shows hint text when empty               |
| Clear Chat               | One-click conversation reset                         |
| Enter Key Support        | Press Enter to send — no click needed                |
| Auto-scroll              | Chat scrolls automatically to latest message         |
| Offline Operation        | No internet or API keys required                     |

---

## Technologies Used

| Technology  | Purpose                                | Version     |
|-------------|----------------------------------------|-------------|
| Python      | Core programming language              | 3.8+        |
| Tkinter     | GUI framework (built into Python)      | Standard    |
| re          | Regular expressions for math parsing   | Standard    |
| datetime    | Live date and time                     | Standard    |
| threading   | Background processing for typing effect| Standard    |
| random      | Random joke/quote selection            | Standard    |
| time        | Delay simulation for typing animation  | Standard    |
| sys         | Python version check                   | Standard    |

No third-party packages required — everything uses Python's standard library.

---

## Project Structure

```
chatbot/
|
|-- main.py           ->  Entry point. Run this file to start the app.
|-- gui.py            ->  Full Tkinter GUI: layout, colors, chat area, buttons
|-- chatbot.py        ->  Chatbot engine: processes input, returns responses
|-- responses.py      ->  All data: jokes, quotes, keyword-response dictionary
|
|-- README.md         ->  Project documentation (this file)
|-- viva_questions.md ->  20 Viva Q&A for exam preparation
|-- requirements.txt  ->  Dependency list (standard library only)
```

---

## Algorithm

```
START

1. LAUNCH APPLICATION
   -> python main.py
   -> Create Tkinter window
   -> Initialize ChatApp and ChatbotEngine
   -> Display time-appropriate greeting

2. WAIT FOR USER INPUT
   -> User types in the Entry field
   -> User presses Send button OR Enter key

3. INPUT PROCESSING  [ChatbotEngine.get_response()]
   |
   |-- Is input empty?
   |      YES -> Return "Please type something"
   |
   |-- Does input contain math operators (+, -, *, /)?
   |      YES -> Extract expression -> eval() -> Return result
   |
   |-- Does input contain "date" or "today"?
   |      YES -> Return datetime.now() formatted date
   |
   |-- Does input contain "time" or "clock"?
   |      YES -> Return datetime.now() formatted time
   |
   |-- Does input contain "joke" or "funny"?
   |      YES -> Return random.choice(JOKES)
   |
   |-- Does input contain "motivat" or "quote"?
   |      YES -> Return random.choice(MOTIVATIONAL_QUOTES)
   |
   |-- Scan RESPONSES dict for any matching keyword?
   |      MATCH -> Return random response from that keyword's list
   |
   +-- No match found
          -> Return random.choice(FALLBACK_RESPONSES)

4. DISPLAY RESPONSE
   -> Show "Python AI Chatbot is typing..." indicator
   -> Wait 0.65 seconds (background thread)
   -> Hide typing indicator
   -> Insert bot message with bot_msg tag (dark bubble, left side)

5. REPEAT from Step 2 until user closes the window

END
```

---

## Flowchart (Text Format)

```
[START: python main.py]
         |
         v
[Create Tkinter Window]
[Initialize ChatApp + ChatbotEngine]
[Display Greeting Message]
         |
         v
[WAIT: User Types Message]
         |
         v
[User Presses Send or Enter]
         |
         v
[Empty Input?] ----YES----> [Show: "Please type something!"]
         |                           |
        NO                           |
         |                           |
         v                           |
[Math Expression?] --YES--> [eval() -> Show Result]
         |                           |
        NO                           |
         |                           |
         v                           |
[Date Query?] ------YES----> [Show Current Date]
         |                           |
        NO                           |
         |                           |
         v                           |
[Time Query?] ------YES----> [Show Current Time]
         |                           |
        NO                           |
         |                           |
         v                           |
[Joke Request?] ----YES----> [random.choice(JOKES)]
         |                           |
        NO                           |
         |                           |
         v                           |
[Motivation Request?] -YES-> [random.choice(QUOTES)]
         |                           |
        NO                           |
         |                           |
         v                           |
[Keyword in RESPONSES?] -YES-> [Return Matched Response]
         |                           |
        NO                           |
         |                           |
         v                           |
[Return FALLBACK Response]           |
         |                           |
         +---------------------------+
         |
         v
[Show "Python AI Chatbot is typing..." indicator]
[Wait 0.65 seconds]
[Hide indicator]
[Display Bot Response in Chat]
         |
         v
[LOOP: Back to Waiting for Input]
```

---

## Future Scope

1. **AI/ML Integration** — Use NLTK, spaCy, or TensorFlow for smarter NLP
2. **Voice Support** — SpeechRecognition (input) + pyttsx3 (output)
3. **Database Memory** — SQLite to save chat history across sessions
4. **Web Version** — Flask/Django app with browser-based chat UI
5. **Live APIs** — OpenWeatherMap, Wikipedia, or OpenAI ChatGPT integration
6. **Sentiment Analysis** — Detect user mood and respond empathetically
7. **Multi-language** — Add Hindi, Bengali, and regional language support
8. **User Profiles** — Login/signup for personalized conversations
9. **Mobile App** — Port to Android/iOS using Kivy or BeeWare
10. **Custom Training** — Let users add their own Q&A pairs via a settings panel

---

## Conclusion

Python AI Chatbot successfully demonstrates a complete, professional-grade rule-based AI chatbot
using only Python's standard library. It achieves all project objectives:

- Clean modular code structure across 4 Python files
- Modern, attractive dark-themed Tkinter GUI
- Functional keyword-based NLP engine
- Real-time date/time, math evaluation, jokes, and motivation
- Well-commented, beginner-friendly code suitable for learning

The project demonstrates core computer science concepts including OOP, event-driven programming,
multi-threading, regular expressions, and GUI development — making it an excellent foundation for
more advanced AI applications.

---

## How to Run

### Requirements
- Python 3.8 or higher (download from https://python.org)
- No pip install needed — uses only standard library!

### Steps
```bash
# Open terminal in the chatbot folder, then:
python main.py
```

### In VS Code
1. File -> Open Folder -> select the chatbot folder
2. Open main.py
3. Press F5 (or click the Run button)
4. The chatbot window opens!

### In Antigravity IDE
1. Set chatbot folder as your workspace
2. Open main.py
3. Press Ctrl+F5 or click Run

---

| Item         | Details                              |
|--------------|--------------------------------------|
| Project Name | Python AI Chatbot                    |
| Course       | BCA - Bachelor of Computer Applications |
| Language     | Python 3                             |
| GUI Library  | Tkinter (Standard Library)           |
| Version      | 1.0                                  |
| Type         | Rule-Based AI Chatbot                |

Made with Python
