def run_chatbot():
    responses = {
        "hello": "Hello! How can I help you today?",
        "hi": "Hi there! What are you working on?",
        "python": "Python is great for AI, ML, and backend scripting.",
        "internship": "Keep building small projects every day and pushing to GitHub.",
        "help": "Ask me about python, internship, or type 'bye' to exit."
    }
    history = []

    while True:
        user_input = input("You: ").strip()
        history.append({"role": "user", "content": user_input})

        lower_input = user_input.lower()
        if lower_input == "bye":
            reply = "Goodbye! See you tomorrow."
            history.append({"role": "assistant", "content": reply})
            print(f"Bot: {reply}")
            break

        reply = "I'm not sure about that. Try another keyword or type 'bye'."
        for keyword, response in responses.items():
            if keyword in lower_input:
                reply = response
                break

        history.append({"role": "assistant", "content": reply})
        print(f"Bot: {reply}")

    return history


if __name__ == "__main__":
    chat_history = run_chatbot()
    print("\nConversation History:")
    for message in chat_history:
        print(message)
        