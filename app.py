from flask import Flask, render_template, request, jsonify
from chatbot import get_bot_response

app = Flask(__name__)

@app.route("/")
def home():
    """Render the homepage."""
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_reply():
    """Handle chat messages via POST request."""
    user_text = request.form.get("msg")
    if not user_text:
        return jsonify({"error": "No message provided"}), 400
    
    response = get_bot_response(user_text)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
