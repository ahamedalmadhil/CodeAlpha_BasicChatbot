def get_reply(message):
    """Return a response based on the user's message."""
    message = message.lower().strip()

    if message == "hello" or message == "hi" or message == "hey":
        return "Hi! Nice to meet you."
    elif message == "how are you":
        return "I'm fine, thanks! How are you?"
    elif message == "good":
        return "That's great to hear!"
    elif message == "what is your name":
        return "I'm a simple Python chatbot."
    elif message == "bye" or message == "exit":
        return "Goodbye! Have a great day."
    else:
        return "Sorry, I don't understand that. Try saying hello, how are you, or bye."


def start_chatbot():
    print("===== BASIC PYTHON CHATBOT =====")
    print("Type 'bye' or 'exit' to end the conversation.")

    while True:
        user_message = input("\nYou: ")
        reply = get_reply(user_message)
        print("Bot:", reply)

        if user_message.lower().strip() in ["bye", "exit"]:
            break


start_chatbot()
