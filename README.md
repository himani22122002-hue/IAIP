# AI Chatbot for Intern Alpha

An improved AI Chatbot project built with Flask and ChatterBot.

## Features
- **NLP Preprocessing:** Uses spaCy and NLTK for better response quality (lemmatization, stop word removal, tokenization).
- **Modern UI:** Responsive design, real-time timestamps, typing indicators, auto-scrolling, and improved interaction.
- **Robustness:** Added comprehensive logging and exception handling.

## Technologies Used
- Python 3.10
- Flask
- ChatterBot (1.2.14)
- spaCy
- NLTK
- SQLite
- HTML5, CSS3, JavaScript (Fetch API)

## Installation

1. Clone this repository.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   # Activate it:
   # Windows: venv\Scripts\activate
   # macOS/Linux: source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Train the chatbot (run once):
   ```bash
   python train.py
   ```

## How to Run

1. Run the Flask app:
   ```bash
   python app.py
   ```
2. Open your web browser and go to `http://127.0.0.1:5000/`.
