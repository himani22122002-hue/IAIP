from chatterbot import ChatBot
import spacy
import nltk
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

def preprocess_text(text):
    """
    Optional preprocessing function.
    This is kept only for demonstration purposes and is
    NOT used while querying ChatterBot.
    """
    text = text.lower().strip()

    doc = nlp(text)

    stop_words = set(stopwords.words("english"))

    tokens = [
        token.lemma_
        for token in doc
        if token.text.lower() not in stop_words and not token.is_punct
    ]

    return " ".join(tokens)


def get_bot_response(user_text):
    """
    Get chatbot response using the original user input.
    """
    response = chatbot.get_response(user_text.strip())
    return str(response)