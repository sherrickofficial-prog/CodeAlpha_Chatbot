# Rule-Based Chatbot (Python Console)

A simple rule-based chatbot built in Python as a beginner project for the CodeAlpha Python Programming Internship. The chatbot reads what the user types and replies using predefined rules (`if-elif-else`). It keeps chatting until the user says "bye".

## Features

- Console-only, uses no external libraries
- Greets the user and chats in a loop until "bye" or "exit"
- Understands: `hello` / `hi` / `hey`, `how are you`, `what is your name`, `help`, `bye` / `exit`
- Case-insensitive and ignores extra spaces (`  HELLO  ` works)
- Handles empty input politely
- Gives a helpful message for anything it doesn't understand

## Requirements

- Python 3

## How to Run

1. Open a terminal in the folder containing `chatbot.py`.
2. Run:

```bash
python chatbot.py
```

*(On macOS/Linux, you may need to use `python3 chatbot.py`. On Windows, `py chatbot.py` also works.)*

## How It Works

- `get_response(user_input)` cleans the input with `.strip().lower()` and returns a reply using `if-elif-else`.
- `main()` runs a `while` loop that asks for input, prints the reply, and stops when the user types "bye" or "exit".

## Sample Conversation

```text
=== CodeBot: A Simple Python Chatbot ===
Hi! I'm CodeBot. Type 'help' to see what I can do, or 'bye' to quit.

You: hello
CodeBot: Hi! How can I help you?

You: How are you
CodeBot: I'm fine, thanks! How about you?

You: what is your name
CodeBot: I'm CodeBot, a simple Python chatbot.

You: 
CodeBot: Please type something.

You: what is the weather
CodeBot: Sorry, I didn't understand that. Type 'help' to see what I can answer.

You: BYE
CodeBot: Goodbye! Have a great day!
```
