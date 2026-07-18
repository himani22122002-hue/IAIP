from chatbot import chatbot
from chatterbot.trainers import ChatterBotCorpusTrainer

def train_bot():
    """Train the chatbot using the English corpus."""
    trainer = ChatterBotCorpusTrainer(chatbot)
    print("Training chatbot with English corpus...")
    trainer.train('chatterbot.corpus.english')
    print("Training complete.")

if __name__ == '__main__':
    train_bot()
