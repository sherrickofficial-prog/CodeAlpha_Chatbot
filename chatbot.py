def get_response(user_input):
    # Decide the chatbot's reply based on what the user typed
    text = user_input.strip().lower()

    if text == "":
        return "Please type something."
    elif text in ("hello", "hi", "hey"):
        return "Hi! How can I help you?"
    elif text == "how are you":
        return "I'm fine, thanks! How about you?"
    elif text == "what is your name":
        return "I'm CodeBot, a simple Python chatbot."
    elif text == "help":
        return (
            "I understand these messages:\n"
            "  - hello / hi / hey\n"
            "  - how are you\n"
            "  - what is your name\n"
            "  - help\n"
            "  - bye / exit"
        )
    elif text in ("bye", "exit"):
        return "Goodbye! Have a great day!"
    else:
        return "Sorry, I didn't understand that. Type 'help' to see what I can answer."


def main():
    print("=== CodeBot: A Simple Python Chatbot ===")
    print("Hi! I'm CodeBot. Type 'help' to see what I can do, or 'bye' to quit.\n")

    # Chat loop: keeps running until the user says bye or exit
    while True:
        user_input = input("You: ")
        reply = get_response(user_input)
        print("CodeBot: " + reply + "\n")

        if user_input.strip().lower() in ("bye", "exit"):
            break


main()
