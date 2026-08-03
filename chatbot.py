"""
Project 1: Rule-Based Chatbot
Organization: Decode Labs

This chatbot responds to predefined user inputs using deterministic,
rule-based logic.
"""


def normalize_input(user_input: str) -> str:
    """
    Normalize user input by:
    1. Removing leading and trailing spaces
    2. Converting the text to lowercase
    3. Removing extra spaces between words
    """
    return " ".join(user_input.lower().strip().split())


def get_response(user_input: str) -> str:
    """
    Return a response based on the user's normalized input.
    """

    responses = {
        "hello": "Hello! How can I help you today?",
        "hi": "Hi there! How are you?",
        "hey": "Hey! Nice to meet you.",
        "how are you": "I'm doing well. Thank you for asking!",
        "what is your name": "My name is DecodeBot.",
        "who are you": "I am a rule-based chatbot created for Decode Labs.",
        "what can you do": (
            "I can respond to greetings, answer predefined questions, "
            "and demonstrate rule-based artificial intelligence."
        ),
        "what is artificial intelligence": (
            "Artificial intelligence is the ability of machines to perform "
            "tasks that normally require human intelligence."
        ),
        "what is ai": (
            "AI stands for Artificial Intelligence. It enables machines "
            "to simulate intelligent decision-making."
        ),
        "tell me a joke": (
            "Why do programmers prefer dark mode? "
            "Because light attracts bugs!"
        ),
        "thank you": "You're welcome!",
        "thanks": "You're welcome! I'm happy to help.",
        "bye": "Goodbye! Have a great day.",
    }

    return responses.get(
        user_input,
        "I'm sorry, I don't understand that. Please try another question.",
    )


def run_chatbot() -> None:
    """
    Start the chatbot and keep it running until the user enters
    an exit command.
    """

    exit_commands = {"exit", "quit", "stop", "goodbye"}

    print("=" * 55)
    print("Welcome to DecodeBot")
    print("A Rule-Based AI Chatbot")
    print("=" * 55)
    print("Type 'help' to see available questions.")
    print("Type 'exit', 'quit', 'stop', or 'goodbye' to end the chat.")

    while True:
        raw_input = input("\nYou: ")
        user_input = normalize_input(raw_input)

        if not user_input:
            print("DecodeBot: Please enter a message.")

        elif user_input in exit_commands:
            print("DecodeBot: Goodbye! Thank you for chatting with me.")
            break

        elif user_input == "help":
            print(
                "\nDecodeBot: You can try asking:\n"
                "- Hello\n"
                "- How are you?\n"
                "- What is your name?\n"
                "- Who are you?\n"
                "- What can you do?\n"
                "- What is AI?\n"
                "- Tell me a joke\n"
                "- Thank you"
            )

        else:
            response = get_response(user_input)
            print(f"DecodeBot: {response}")


if __name__ == "__main__":
    run_chatbot()