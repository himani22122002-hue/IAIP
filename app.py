from flask import Flask, render_template, request, jsonify
from chatbot import get_bot_response
import logging
import sys

app = Flask(__name__)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)

@app.errorhandler(Exception)
def handle_exception(e):
    """Global error handler to prevent server crashes."""
    logging.error(f"Unhandled exception: {e}")
    return jsonify({"error": "An internal server error occurred."}), 500

@app.route("/")
def home():
    """Render the homepage."""
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_reply():
    """Handle chat messages via POST request with error handling."""
    try:
        user_text = request.form.get("msg")
        if not user_text:
            return jsonify({"error": "No message provided"}), 400
        
        logging.info(f"User input: {user_text}")
        
        response = get_bot_response(user_text)
        
        logging.info(f"Bot response: {response}")
        return jsonify({"response": response})
    
    except Exception as e:
        logging.error(f"Error processing message: {e}")
        return jsonify({"error": "Failed to get response."}), 500

if __name__ == "__main__":
    app.run(debug=True)
