# Rule-Based AI Chatbot

## Project Overview

This project is a simple rule-based chatbot developed as part of the Artificial Intelligence Internship program at Decode Labs.

The chatbot uses deterministic decision-making logic to respond to predefined user inputs. It demonstrates fundamental artificial intelligence concepts, including input processing, control flow, intent matching, knowledge representation, and fallback handling.

## Project Goal

The goal of this project is to create a chatbot that:

* Responds to predefined user inputs
* Handles greetings and exit commands
* Uses conditional logic for decision-making
* Runs continuously until the user chooses to exit
* Handles unknown inputs with a fallback response

## Features

* Continuous conversation loop
* Input normalization
* Case-insensitive input handling
* Removal of unnecessary whitespace
* Multiple greeting responses
* Multiple exit commands
* Dictionary-based knowledge base
* Help command
* Default fallback response
* Clean program termination

## Technologies Used

* Python 3
* Python dictionaries
* Conditional statements
* Functions
* Loops
* Sets
* String-processing methods

## Project Structure

```text
rule-based-chatbot/
│
├── chatbot.py
├── README.md
└── screenshots/
```

## How the Chatbot Works

The chatbot follows the Input-Process-Output model.

### Input

The program receives a message from the user through the Python `input()` function.

### Process

The input is normalized by:

* Converting it to lowercase
* Removing leading and trailing whitespace
* Removing repeated spaces

The normalized input is then checked against exit commands, special commands, and predefined chatbot intents.

### Output

If the input matches a predefined intent, the chatbot returns the associated response. Otherwise, it displays a fallback message.

## How to Run the Project

1. Make sure Python 3 is installed.
2. Open a terminal inside the project folder.
3. Run the following command:

```bash
python chatbot.py
```

On some Windows systems, use:

```bash
py chatbot.py
```

## Example Conversation

```text
You: Hello
DecodeBot: Hello! How can I help you today?

You: What is AI?
DecodeBot: AI stands for Artificial Intelligence. It enables machines to simulate intelligent decision-making.

You: Tell me a joke
DecodeBot: Why do programmers prefer dark mode? Because light attracts bugs!

You: exit
DecodeBot: Goodbye! Thank you for chatting with me.
```

## Concepts Demonstrated

### Rule-Based Artificial Intelligence

The chatbot follows explicit rules instead of learning from data. Every supported user input is connected to a predefined response.

### Deterministic Behavior

The same normalized input always produces the same response. This makes the system predictable and traceable.

### Input Sanitization

Input sanitization allows variations such as `HELLO`, `hello`, and `hello` to be interpreted as the same intent.

### Fallback Handling

When the chatbot cannot find a matching intent, it returns a default response rather than crashing.

### White-Box Architecture

The chatbot’s decisions can be inspected directly in the source code. Every response can be traced to a specific rule.

## Limitations

* The chatbot only understands predefined inputs.
* It does not learn from previous conversations.
* It does not understand context.
* It relies mainly on exact intent matching.
* It cannot generate new responses independently.

## Future Improvements

Future versions could include:

* Keyword-based intent matching
* Multiple possible responses for each intent
* Conversation history
* Graphical user interface
* Natural language processing
* Fuzzy matching
* Semantic similarity
* Machine-learning-based intent classification

## Author

Sadik Mahmud

Artificial Intelligence Intern
Decode Labs
