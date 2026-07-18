from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

# Initialize the chatbot
# We use SQLStorageAdapter for persistence
chatbot = ChatBot(
    'InternAlphaBot',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    database_uri='sqlite:///db.sqlite3',
    logic_adapters=[
        'chatterbot.logic.BestMatch',
        'chatterbot.logic.MathematicalEvaluation'
    ]
)

def get_bot_response(user_text):
    """Get response from the chatbot."""
    return str(chatbot.get_response(user_text))
