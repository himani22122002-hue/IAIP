from chatbot import chatbot
from chatterbot.trainers import ChatterBotCorpusTrainer

def train_bot():
    """Train the chatbot using English corpus and custom data."""
    trainer = ChatterBotCorpusTrainer(chatbot)
    
    print("Training chatbot with English corpus...")
    trainer.train('chatterbot.corpus.english')
    
    print("Training chatbot with custom data...")
    trainer.train('./data/custom.yml')
    
    print("Training complete.")

if __name__ == '__main__':
    train_bot()
