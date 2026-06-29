import random

def chatbot():
    print("=== Simple Chatbot ===")
    print("Type 'bye' to exit.\n")

    responses = {
        "hello": ["Hi!", "Hello!", "Hey there!"],
        "how are you": [
            "I'm doing well!",
            "I'm fine, thank you!",
            "I'm great!"
        ],
        "your name": [
            "My name is Python Bot.",
            "You can call me ChatBot."
        ],
        "help": [
            "I can answer simple questions.",
            "Try saying hello or asking my name."
        ],
        "thank you": [
            "You're welcome!",
            "Happy to help!"
        ]
    }

    while True:
        user = input("You: ").lower()

        if user == "byeeeee":
            print("Bot: Goodbye!")
            break

        found = False

        for key in responses:
            if key in user:
                print("Bot:", random.choice(responses[key]))
                found = True
                break

        if not found:
            print("Bot: Sorry, I don't understand that.")


if __name__ == "__main__":
    chatbot()