# History Q&A Chatbot

An AI-powered chatbot designed to answer historical questions using Natural Language Processing and Large Language Models (LLMs).

---

## Overview

The History Q&A Chatbot helps users explore historical events, personalities, empires, wars, and civilizations through an interactive conversational interface.

Users can ask questions in natural language and receive intelligent, context-aware answers instantly.

---

## Features

-  AI-powered conversational chatbot
-  Answers historical questions interactively
-  Natural Language Processing support
-  User-friendly Streamlit interface
-  Fast and responsive Q&A system
-  Context-aware responses

---

##  Tech Stack

- Python
- Streamlit
- LangChain
- OpenAI / LLM APIs
- Pandas
- NLP Libraries

---

##  Project Structure

History-Q-A-chatbot/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Dependencies
├── data/                  # Historical datasets or files
├── utils/                 # Helper functions
└── README.md

---

##  Installation

1. Clone the repository

git clone https://github.com/D-Bavanapriya/History-Q-A-chatbot.git

cd History-Q-A-chatbot

2️. Create virtual environment
uv venv

Activate environment:

Windows
.venv\Scripts\activate
Linux/macOS
source .venv/bin/activate

3️. Install dependencies
uv pip install -r requirements.txt

4. Environment Variables

Create a .env file:

OPENAI_API_KEY="your_api_key_here"

5. Run the Application
streamlit run app.py
