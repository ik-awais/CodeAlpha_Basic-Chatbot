"""
Basic Rule-Based Chatbot
Matches user input against keyword rules and returns predefined responses.
"""
import random
import re
# Each rule: (compiled regex pattern, list of possible responses)
RULES = [
    (re.compile(r"\b(hi|hello|hey|howdy|sup)\b", re.I),
     ["Hey! How can I help you?", "Hello! What's up?", "Hi there!"]),
    (re.compile(r"\b(how are you|how r u|you good|you okay)\b", re.I),
     ["I'm doing great, thanks for asking!", "All good on my end. What about you?", "Running smoothly!"]),
    (re.compile(r"\b(what is your name|who are you|your name)\b", re.I),
     ["I'm CodeBot, your Python-powered assistant.", "They call me CodeBot. Nice to meet you!"]),
    (re.compile(r"\b(what can you do|help|commands)\b", re.I),
     ["I can chat with you! Try: greetings, ask how I am, my name, a joke, or say bye."]),
    (re.compile(r"\b(joke|funny|laugh|haha)\b", re.I),
     [
         "Why do Python devs wear glasses? Because they can't C#.",
         "How do you comfort a JavaScript bug? You console it.",
         "Why did the programmer quit? Because they didn't get arrays.",
     ]),
    (re.compile(r"\b(time|date|today)\b", re.I),
     ["I don't have a clock, but your OS does! Try the `date` command in your terminal."]),
    (re.compile(r"\b(thanks|thank you|thx|ty)\b", re.I),
     ["You're welcome!", "Anytime!", "Happy to help!"]),
    (re.compile(r"\b(bye|goodbye|exit|quit|see you|cya)\b", re.I),
     ["Goodbye! Have a great day!", "See you later!", "Bye! Take care."]),
    (re.compile(r"\b(weather)\b", re.I),
     ["I'm offline, so no weather data. Check weather.com!"]),
    (re.compile(r"\b(python|programming|code|coding)\b", re.I),
     ["Python is awesome! One of my favourite languages.", "Code more, sleep less — just kidding, sleep is important too."]),
]
FALLBACKS = [
    "Hmm, I'm not sure about that. Try asking something else.",
    "I didn't quite catch that. Could you rephrase?",
    "Interesting! I don't have a response for that yet.",
    "I'm still learning. Ask me something simpler!",
]
def get_response(user_input: str) -> tuple[str, bool]:
    """Return (response_text, should_exit)."""
    user_input = user_input.strip()
    if not user_input:
        return "Say something!", False
    for pattern, responses in RULES:
        if pattern.search(user_input):
            response = random.choice(responses)
            # Check if it's a farewell
            is_exit = bool(re.search(r"\b(bye|goodbye|exit|quit|see you|cya)\b", user_input, re.I))
            return response, is_exit
    return random.choice(FALLBACKS), False
def chat():
    print("=" * 45)
    print("   CODEBOT — Rule-Based Chatbot")
    print("=" * 45)
    print('Type a message and press Enter. Say "bye" to exit.\n')
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            break
        if not user_input:
            continue
        response, should_exit = get_response(user_input)
        print(f"Bot: {response}\n")
        if should_exit:
            break

if __name__ == "__main__":
    chat()