from chatterbot import ChatBot
import spacy
import nltk
import datetime
from nltk.corpus import stopwords

# Ensure necessary NLTK data is downloaded
try:
    nltk.data.find("corpora/stopwords")
except LookupError:
    nltk.download("stopwords")

# Load spaCy model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    import subprocess
    import sys
    subprocess.run([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
    nlp = spacy.load("en_core_web_sm")

# Initialize the chatbot
chatbot = ChatBot(
    'NovaBot',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    database_uri='sqlite:///db.sqlite3',
    logic_adapters=[
        'chatterbot.logic.BestMatch',
        'chatterbot.logic.MathematicalEvaluation'
    ]
)

def rule_based_responder(text):
    """Returns accurate predefined answers for common questions."""
    text = text.lower()

    if "your name" in text:
        return "I am NovaBot."
    elif "who created you" in text:
        return "I was created by the interns at Intern Alpha."
    elif "where do you live" in text:
        return "I live in the digital world, inside this server!"
    elif "what can you do" in text:
        return "I can chat, answer questions about programming, tech, and general knowledge."
    elif "capital of india" in text or "india capital" in text:
        return "The capital of India is New Delhi."
    elif "who is the prime minister of india" in text:
        return "The prime minister of India is Narendra Modi."
    elif "today's date" in text:
        return datetime.datetime.now().strftime("%B %d, %Y")
    elif "current time" in text:
        return datetime.datetime.now().strftime("%H:%M:%S")
    elif "thank you" in text:
        return "You're welcome!"
    elif "bye" in text or "goodbye" in text:
        return "Goodbye! Have a great day."
    elif "hello" in text or "hi" in text:
        return "Hello! How can I help you today?"

    return None

def get_bot_response(user_text):
    """
    Get response from the chatbot.
    Checks rule-based responses first, then queries ChatterBot with a threshold.
    """
    # 1. Check rule-based responses
    rule_response = rule_based_responder(user_text)
    if rule_response:
        return rule_response

    # 2. Query ChatterBot
    response = chatbot.get_response(user_text.strip())

    # 3. Check confidence threshold
    if response.confidence < 0.50:
        return "I'm sorry, I don't know the answer to that yet. Could you ask something else?"

    return str(response)