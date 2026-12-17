# ==========================================
# CODEALPHA INTERNSHIP
# TASK 4: BASIC CHATBOT
# ==========================================

import datetime

print("=" * 45)
print("       WELCOME TO PYTHON CHATBOT")
print("=" * 45)

print("\nHello! I am your Python chatbot.")
print("You can chat with me by typing messages.")
print("Type 'bye' to end the conversation.")

name = input("\nBot: What is your name? ")
print(f"Bot: Nice to meet you, {name}!")

print("\nBot: How can I help you today?")

while True:

    user_input = input(f"\n{name}: ").lower().strip()

    # Greetings
    if user_input in ["hello", "hi", "hey", "hai"]:
        print("Bot: Hello! How can I help you?")

    # Asking about the bot
    elif user_input in ["how are you", "how are you?"]:
        print("Bot: I am doing great! Thanks for asking.")

    # Asking bot's name
    elif user_input in ["what is your name", "who are you"]:
        print("Bot: I am PyBot, your friendly Python chatbot!")

    # User's feelings
    elif user_input in ["i am fine", "i am good", "good"]:
        print("Bot: That's wonderful! Keep smiling.")

    elif user_input in ["i am sad", "sad"]:
        print("Bot: I hope your day gets better. Stay positive!")

    # Asking about programming
    elif "python" in user_input:
        print("Bot: Python is a popular and beginner-friendly programming language.")

    # Asking about hobbies
    elif "hobby" in user_input:
        print("Bot: My hobby is chatting and helping people!")

    # Asking for a joke
    elif "joke" in user_input:
        print("Bot: Why do programmers prefer dark mode?")
        print("Bot: Because light attracts bugs!")

    # Asking for date
    elif "date" in user_input:
        today = datetime.date.today()
        print("Bot: Today's date is:", today)

    # Asking for time
    elif "time" in user_input:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print("Bot: The current time is:", current_time)

    # Asking for help
    elif user_input in ["help", "what can you do"]:
        print("\nBot: Here are some things you can ask me:")
        print("1. Say hello")
        print("2. Ask how I am")
        print("3. Ask about Python")
        print("4. Ask for a joke")
        print("5. Ask for the date")
        print("6. Ask for the time")
        print("7. Type bye to exit")

    # Thank you response
    elif "thank" in user_input:
        print("Bot: You're most welcome!")

    # Exit chatbot
    elif user_input in ["bye", "exit", "quit"]:
        print(f"Bot: Goodbye, {name}! It was nice chatting with you.")
        print("Thank you for using PyBot!")
        break

    # Unknown input
    else:
        print("Bot: Sorry, I don't understand that.")
        print("Bot: Type 'help' to see what I can do.")

print("\n" + "=" * 45)
print("          CHAT SESSION ENDED")
print("=" * 45)
