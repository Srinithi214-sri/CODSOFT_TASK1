# ChatBuddy – Rule-Based Chatbot

## About the Project

ChatBuddy is a simple interactive chatbot developed using Python and Streamlit. It uses predefined rules, conditional statements, and pattern matching techniques to identify user messages and generate appropriate responses.

## Features

- Greeting and conversation handling
- Rule-based response generation
- Regular expression pattern matching
- Randomized chatbot responses
- Date and time information
- Programming-related information
- Jokes and fun facts
- Study tips and motivational responses
- Interactive web-based chat interface
- Conversation history and clear chat functionality
- Default responses for unknown questions

## Technologies Used

- Python
- Streamlit
- Regular Expressions (re)
- Random module
- Datetime module

## Project Structure

```text
RuleBasedChatbot/
├── chatbot.py
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd RuleBasedChatbot
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
streamlit run app.py
```

## How It Works

The chatbot processes user input using lowercase conversion, regular expressions, keyword matching, and predefined conditional rules. It then selects an appropriate response based on the detected pattern.

## Project Type

Python-based Rule-Based Chatbot