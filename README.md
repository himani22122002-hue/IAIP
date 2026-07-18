# 🤖 NovaBot - AI Chatbot

NovaBot is an AI-powered chatbot developed using **Python, Flask, ChatterBot, spaCy, and NLTK**. It is designed to provide interactive conversations, answer general knowledge and programming-related questions, perform basic mathematical calculations, and deliver a smooth user experience through a modern web interface.

---

## ✨ Features

- Interactive AI chatbot
- Rule-based responses for common queries
- General knowledge question answering
- Programming and technology-related responses
- Mathematical expression evaluation
- Modern and responsive user interface
- Typing animation for better user experience
- Dark/Light mode support
- Intelligent fallback responses for unknown queries

---

## 🛠️ Technologies Used

- Python
- Flask
- ChatterBot
- NLTK
- spaCy
- HTML5
- CSS3
- JavaScript
- SQLite

---

## 📂 Project Structure

```
IAIP/
│── app.py
│── chatbot.py
│── train.py
│── requirements.txt
│── README.md
│── .gitignore
│── LICENSE
│
├── data/
│   └── custom.yml
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
└── db.sqlite3
```

---

## ⚙️ Installation

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 3. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the spaCy language model

```bash
python -m spacy download en_core_web_sm
```

### 5. Train the chatbot

```bash
python train.py
```

### 6. Run the application

```bash
python app.py
```

Open the application in your browser:

```
http://127.0.0.1:5000
```

---

## 💬 Sample Questions

- Hello
- What is your name?
- Are you human?
- What is Python?
- What is Flask?
- What is Artificial Intelligence?
- What is Machine Learning?
- Capital of India
- Capital of Japan
- Who is Mahatma Gandhi?
- Who built the Taj Mahal?
- What is SQL?
- 25 + 75

---

## 📌 Future Improvements

- Voice input and output
- Multi-language support
- Integration with external APIs
- Database-driven knowledge base
- User authentication and chat history
- AI model integration for advanced conversations

---

## 📄 License

This project is intended for educational and learning purposes.