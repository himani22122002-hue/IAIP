from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer
import spacy
import nltk
from nltk.corpus import stopwords

# Ensure necessary NLTK data is downloaded
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

# Load spaCy model for lemmatization
# Assumes 'en_core_web_sm' is installed. If not, user should run: python -m spacy download en_core_web_sm
try:
    nlp = spacy.load('en_core_web_sm')
except OSError:
    import subprocess
    subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])
    nlp = spacy.load('en_core_web_sm')

# Initialize the chatbot
chatbot = ChatBot(
    'InternAlphaBot',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    database_uri='sqlite:///db.sqlite3',
    logic_adapters=[
        'chatterbot.logic.BestMatch',
        'chatterbot.logic.MathematicalEvaluation'
    ]
)

def preprocess_text(text):
    """
    Preprocess user input: lowercase, strip, tokenize, 
    remove stop words, and lemmatize.
    """
    # Lowercase and remove extra spaces
    text = text.lower().strip()
    
    # Process with spaCy
    doc = nlp(text)
    
    # Lemmatize and filter stop words
    stop_words = set(stopwords.words('english'))
    tokens = [token.lemma_ for token in doc if token.text not in stop_words and not token.is_punct]
    
    return " ".join(tokens)

def get_bot_response(user_text):
    """Get response from the chatbot after preprocessing the input."""
    processed_text = preprocess_text(user_text)
    return str(chatbot.get_response(processed_text))
