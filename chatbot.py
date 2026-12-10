
import re
import random
from datetime import datetime


def chatbot_response(user_input):

    user_input = user_input.lower().strip()

    if re.search(r"\b(hello|hi|hey)\b", user_input):
        responses = [
            "Hello! Nice to meet you!",
            "Hey there! How can I help?",
            "Hi! What would you like to know?"
        ]
        return random.choice(responses)

    elif re.search(r"\b(your name|who are you)\b", user_input):
        return "I'm ChatBuddy, your virtual assistant!"

    elif re.search(r"\b(how are you|how's it going)\b", user_input):
        return "I'm doing great! Thanks for asking."

    elif re.search(r"\b(thank you|thanks)\b", user_input):
        return "You're welcome! Happy to help."

    elif "date" in user_input:
        today = datetime.now().strftime("%d-%m-%Y")
        return f"Today's date is {today}."

    elif "time" in user_input:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."

    elif re.search(r"\b(bye|goodbye)\b", user_input):
        return "Goodbye! Have a great day!"

    elif "help" in user_input:
        return (
            "I can respond to greetings, tell you my name, "
            "answer date and time questions, and more!"
        )

    else:
        return "Sorry, I don't understand that. Can you ask something else?"


if __name__ == "__main__":

    print("ChatBuddy: Hello! I'm your virtual assistant.")
    print("Type 'exit' to end the conversation.")

    while True:

        user = input("You: ")

        if user.lower().strip() == "exit":
            print("ChatBuddy: Goodbye!")
            break

        response = chatbot_response(user)

        print("ChatBuddy:", response)
