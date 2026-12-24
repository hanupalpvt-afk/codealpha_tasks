
import random
from datetime import datetime

# =====================================
#       CODEALPHA BASIC CHATBOT
# =====================================

print("\n====================================")
print("       WELCOME TO PYTHON BOT")
print("====================================")

print("\nBot: Hello! I am PyBot.")
print("Bot: Your friendly Python chatbot.")
print("Bot: Type 'help' to see what I can do.")
print("Bot: Type 'bye' to exit the chatbot.")

# Predefined responses
responses = {
    "hello": [
        "Hello! Nice to meet you!",
        "Hey there! How can I help you?",
        "Hi! Welcome to PyBot."
    ],

    "how are you": [
        "I am doing great! Thanks for asking.",
        "I am fine. How about you?",
        "All systems running perfectly!"
    ],

    "name": [
        "My name is PyBot.",
        "I am PyBot, your virtual assistant."
    ],

    "thank you": [
        "You're welcome!",
        "Happy to help!",
        "Anytime! Have a great day."
    ],

    "python": [
        "Python is a popular programming language.",
        "Python is used in AI, Data Science and Web Development.",
        "Python is known for its simple and readable syntax."
    ],

    "bye": [
        "Goodbye! Have a wonderful day!",
        "See you soon! Keep learning Python.",
        "Bye! It was nice chatting with you."
    ]
}

# Random jokes
jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why was the computer cold? Because it left its Windows open!",
    "Why do Python programmers wear glasses? Because they cannot C!"
]

# Chatbot function
def chatbot(user_input):

    message = user_input.lower().strip()

    if message == "":
        return "Please type something."

    elif message in ["bye", "exit", "quit"]:
        return random.choice(responses["bye"])

    elif "hello" in message or "hi" in message or "hey" in message:
        return random.choice(responses["hello"])

    elif "how are you" in message:
        return random.choice(responses["how are you"])

    elif "your name" in message or "who are you" in message:
        return random.choice(responses["name"])

    elif "thank" in message:
        return random.choice(responses["thank you"])

    elif "python" in message:
        return random.choice(responses["python"])

    elif "time" in message:
        current_time = datetime.now().strftime("%I:%M %p")
        return "Current time is " + current_time

    elif "date" in message:
        current_date = datetime.now().strftime("%d-%m-%Y")
        return "Today's date is " + current_date

    elif "joke" in message:
        return random.choice(jokes)

    elif "help" in message:
        return """
I can help you with:

1. Greetings
2. Your name
3. How are you
4. Python information
5. Current date and time
6. Random jokes
7. Saying goodbye

Try asking me something!
"""

    else:
        return "Sorry, I don't understand that. Type 'help' to see what I can do."


# Main conversation loop
while True:

    user = input("\nYou: ")

    reply = chatbot(user)

    print("PyBot:", reply)

    if user.lower().strip() in ["bye", "exit", "quit"]:
        break

print("\nChatbot session ended.")
print("Thank you for using PyBot!")
