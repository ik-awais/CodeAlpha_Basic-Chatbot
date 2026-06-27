# CodeAlpha Basic Chatbot

A rule based conversational chatbot built in Python as part of the CodeAlpha Python Programming Internship.

## Demo

```
=============================================
   CODEBOT — Rule-Based Chatbot
=============================================
Type a message and press Enter. Say "bye" to exit.

You: hello
Bot: Hey! How can I help you?

You: tell me a joke
Bot: Why do Python devs wear glasses? Because they can't C#.

You: thanks
Bot: Anytime!

You: bye
Bot: Goodbye! Have a great day!
```

## Features

- 10 intent categories matched via `re` regex patterns
- Multiple randomised responses per intent — no two conversations feel identical
- Graceful exit on farewell keywords (`bye`, `quit`, `exit`, etc.)
- Handles empty input and keyboard interrupts cleanly

## Supported Intents

| Intent | Example inputs |
|--------|---------------|
| Greeting | `hello`, `hi`, `hey` |
| Wellbeing | `how are you`, `you good` |
| Identity | `what is your name`, `who are you` |
| Help | `what can you do`, `help` |
| Jokes | `tell me a joke`, `say something funny` |
| Time/Date | `what time is it`, `today's date` |
| Thanks | `thanks`, `thank you` |
| Farewell | `bye`, `goodbye`, `exit` |
| Weather | `what's the weather` |
| Python/Code | `I love Python`, `coding is fun` |

## How to Run

```bash
python chatbot.py
```

Requires Python 3.10+ , no external dependencies.

## Project Structure

```
CodeAlpha_Basic-Chatbot/
└── chatbot.py
```

## Key Concepts

`re` (regex) · `if-elif` logic · functions · loops · `random` · `input/output`

## Internship

**Program:** CodeAlpha Python Programming Internship  
**Task:** (Task 4) Basic Chatbot  
**GitHub:** [ik-awais](https://github.com/ik-awais)