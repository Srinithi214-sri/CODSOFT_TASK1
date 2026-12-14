
import re
import random
from datetime import datetime


def normalize_input(text):
    text = text.lower().strip()

    replacements = {
        "ur": "your", "u": "you", "r": "are",
        "thx": "thanks", "tysm": "thanks",
        "pls": "please", "plz": "please",
        "abt": "about", "wat": "what",
        "wats": "what is", "gud": "good",
        "bcoz": "because", "k": "okay",
        "ya": "yes", "yep": "yes"
    }

    text = re.sub(r"(.)\1{2,}", r"\1\1", text)
    text = re.sub(r"[^\w\s]", " ", text)
    words = text.split()
    text = " ".join(replacements.get(w, w) for w in words)

    return re.sub(r"\s+", " ", text).strip()


def chatbot_response(user_input):

    text = normalize_input(user_input)

    if not text:
        return "Please type something!"

    rules = [
        (r"\b(h+i+|he+y+|hello+|good morning|good afternoon|good evening)\b",
         ["Hello! Nice to meet you!", "Hey there! How can I help?", "Hi! Welcome to ChatBuddy!"]),

        (r"\b(your name|who are you|introduce yourself|what is your name)\b",
         ["I'm ChatBuddy, your virtual assistant!"]),

        (r"\b(age|how old are you|your age)\b",
         ["I'm a virtual chatbot, so I don't have a human age!"]),

        (r"\b(who created you|who made you|your creator)\b",
         ["I was created using Python and rule-based programming!"]),

        (r"\b(what can you do|your features|your capabilities)\b",
         ["I can chat, explain programming, tell jokes, share facts and provide study tips!"]),

        (r"\b(how are you|how is it going|how are things)\b",
         ["I'm doing great! Thanks for asking.", "Fantastic! How about you?"]),

        (r"\b(thank you|thanks)\b",
         ["You're welcome!", "Happy to help!", "Anytime!"]),

        (r"\b(sorry|i apologize)\b",
         ["No worries! It's completely okay."]),

        (r"\b(bye|goodbye|see you|take care|good night)\b",
         ["Goodbye! Have a wonderful day!"]),

        (r"\b(date|today.*date|current date)\b",
         [f"Today's date is {datetime.now():%d-%m-%Y}."]),

        (r"\b(time|current time|time now)\b",
         [f"The current time is {datetime.now():%I:%M %p}."]),

        (r"\b(what day|which day|day today)\b",
         [f"Today is {datetime.now():%A}."]),

        (r"\b(python)\b",
         ["Python is a high-level programming language used in AI, ML, web development and data science."]),

        (r"\b(java)\b",
         ["Java is an object-oriented programming language used in software and backend development."]),

        (r"\b(c programming|c language)\b",
         ["C is a general-purpose language widely used in system programming."]),

        (r"\b(html)\b",
         ["HTML stands for HyperText Markup Language. It structures web pages."]),

        (r"\b(css)\b",
         ["CSS is used to style web pages with colors, layouts and fonts."]),

        (r"\b(javascript)\b",
         ["JavaScript makes websites interactive and dynamic."]),

        (r"\b(artificial intelligence|what is ai|about ai)\b",
         ["AI enables machines to perform tasks that normally require human intelligence."]),

        (r"\b(machine learning|what is ml)\b",
         ["Machine Learning allows computers to learn patterns from data and make predictions."]),

        (r"\b(deep learning|neural networks)\b",
         ["Deep Learning uses multi-layered neural networks to learn complex patterns."]),

        (r"\b(database|databases|dbms)\b",
         ["A database is an organized collection of information that can be stored and managed."]),

        (r"\b(programming|coding|write code)\b",
         ["Programming means writing instructions that tell computers what to do."]),

        (r"\b(learn coding|learn programming|start coding|how to code)\b",
         ["Start with one language, learn its basics, practice daily and build projects!"]),

        (r"\b(motivate me|motivation|feeling lazy|inspire me)\b",
         ["Believe in yourself! Every expert was once a beginner.",
          "Small progress every day leads to big results.",
          "Never give up on your dreams!"]),

        (r"\b(study tips|study better|how to study|focus on studies)\b",
         ["Try 25-minute study sessions, take short breaks and avoid distractions."]),

        (r"\b(joke|make me laugh|funny)\b",
         ["Why do programmers prefer dark mode? Because light attracts bugs!",
          "Why did the computer go to the doctor? It had a virus!"]),

        (r"\b(fun fact|interesting fact)\b",
         ["Octopuses have three hearts!",
          "The first computer programmer was Ada Lovelace."]),

        (r"\b(bored|feeling bored|i am bored)\b",
         ["Let's make things interesting! Want to hear a joke?",
          "Try learning something new or solving a coding problem!"]),

        (r"\b(weather|is it raining|temperature outside)\b",
         ["I can't check live weather yet, but I can chat about other topics!"]),

        (r"\b(hobby|hobbies|free time)\b",
         ["Reading, coding, painting, music and sports are great hobbies!"]),

        (r"\b(favorite color|favourite color|your color)\b",
         ["I like purple! It gives me a creative vibe."]),

        (r"\b(dream|dreams|goals|ambition)\b",
         ["Dream big and work towards your goals one step at a time!"]),

        (r"\b(friend|friends|can we be friends)\b",
         ["Of course! I'm always here for a friendly chat!"]),

        (r"\b(love|do you love me|i love you)\b",
         ["That's sweet of you! I'm happy to chat with you."]),

        (r"\b(help|what should i ask|your commands)\b",
         ["Ask me about programming, AI, date, time, jokes, fun facts, study tips and more!"])
    ]

    for pattern, responses in rules:
        if re.search(pattern, text):
            return random.choice(responses)

    return random.choice([
        "I'm not sure I understand. Could you rephrase that?",
        "That's interesting! Can you ask differently?",
        "I haven't learned that response yet. Try another question!",
        "Sorry, I don't have a predefined response for that."
    ])


if __name__ == "__main__":

    print("ChatBuddy: Hello! I'm your virtual assistant!")
    print("Type 'exit' to end the conversation.")

    while True:
        user = input("You: ")

        if user.lower().strip() == "exit":
            print("ChatBuddy: Goodbye!")
            break

        print("ChatBuddy:", chatbot_response(user))
