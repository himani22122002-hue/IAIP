from chatterbot import ChatBot
import re
import datetime

# Initialize the chatbot
chatbot = ChatBot(
    "NovaBot",
    storage_adapter="chatterbot.storage.SQLStorageAdapter",
    database_uri="sqlite:///db.sqlite3",
    logic_adapters=[
        "chatterbot.logic.BestMatch",
        "chatterbot.logic.MathematicalEvaluation"
    ]
)


def rule_based_responder(text):
    """
    Returns predefined responses for common questions.
    """

    text = re.sub(r"[^\w\s]", "", text.lower()).strip()

    # ---------------- Greetings ----------------

    if text in ["hi", "hello", "hey", "hii", "good morning", "good evening"]:
        return "Hello! How can I help you today?"

    if "how are you" in text:
        return "I'm doing great! Thank you for asking."

    if "thank" in text:
        return "You're welcome! Happy to help."

    if text in ["bye", "goodbye", "see you"]:
        return "Goodbye! Have a wonderful day."

    # ---------------- Identity ----------------

    if "your name" in text:
        return "I am NovaBot."

    if "who created you" in text or "who made you" in text:
        return "I was created as an AI chatbot project using Python, Flask and ChatterBot."

    if "are you human" in text:
        return "No. I am an AI chatbot created to assist users."

    if "where do you live" in text or "where are you from" in text:
        return "I live in the digital world and run inside this web application."

    if "what can you do" in text:
        return (
            "I can answer questions about programming, technology, "
            "general knowledge and have friendly conversations."
        )

    # ---------------- India ----------------

    if "capital of india" in text:
        return "The capital of India is New Delhi."

    if "prime minister of india" in text:
        return "The Prime Minister of India is Narendra Modi."

    if "mahatma gandhi" in text:
        return (
            "Mahatma Gandhi was the leader of India's non-violent "
            "independence movement and is known as the Father of the Nation."
        )

    if "red fort" in text:
        return (
            "The Red Fort is located in Delhi, India. It was built by "
            "Emperor Shah Jahan."
        )

    if "taj mahal" in text and (
        "who built" in text or
        "built" in text or
        "builder" in text
    ):
        return (
            "The Taj Mahal was built by Mughal Emperor Shah Jahan in memory "
            "of his wife Mumtaz Mahal."
        )

    if "taj mahal" in text:
        return "The Taj Mahal is located in Agra, Uttar Pradesh, India."

    # ---------------- World Capitals ----------------

    if "capital of australia" in text:
        return "The capital of Australia is Canberra."

    if "capital of japan" in text:
        return "The capital of Japan is Tokyo."

    if "capital of usa" in text or "capital of united states" in text:
        return "The capital of the United States is Washington, D.C."

    if "capital of china" in text:
        return "The capital of China is Beijing."

    if "capital of france" in text:
        return "The capital of France is Paris."

    if "capital of germany" in text:
        return "The capital of Germany is Berlin."

    # ---------------- Technology ----------------

    if "what is python" in text:
        return (
            "Python is a high-level, interpreted programming language "
            "known for its simplicity and readability."
        )

    if "what is flask" in text:
        return (
            "Flask is a lightweight Python web framework used to build "
            "web applications and APIs."
        )

    if "what is html" in text:
        return "HTML is the standard markup language used to create web pages."

    if "what is css" in text:
        return "CSS is used to style and design HTML web pages."

    if "what is javascript" in text:
        return (
            "JavaScript is a programming language used to make websites "
            "interactive."
        )

    if "what is sql" in text:
        return (
            "SQL (Structured Query Language) is used to manage and query "
            "relational databases."
        )

    if "what is ai" in text or "artificial intelligence" in text:
        return (
            "Artificial Intelligence is the simulation of human intelligence "
            "by machines."
        )

    if "machine learning" in text:
        return (
            "Machine Learning is a branch of AI that enables computers "
            "to learn from data."
        )

    # ---------------- Date & Time ----------------

    if "date" in text:
        return datetime.datetime.now().strftime("Today's date is %d %B %Y.")

    if "time" in text:
        return datetime.datetime.now().strftime("Current time is %I:%M %p.")

    return None


def get_bot_response(user_text):
    """
    Returns chatbot response.
    """

    # Rule-based answers
    rule_response = rule_based_responder(user_text)

    if rule_response:
        return rule_response

    # ChatterBot response
    response = chatbot.get_response(user_text)

    # Confidence threshold
    if response.confidence < 0.50:
        return (
            "I'm sorry, I don't know the answer to that yet. "
            "Could you ask something else?"
        )

    return str(response)