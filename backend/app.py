from flask import Flask, request, jsonify
from flask_cors import CORS
from model import ChatBotModel
from data_manager import DataManager
import os

print("Starting Flask Server...")
app = Flask(__name__)
CORS(app)

print("Initializing paths...")
# Initialize model and data manager
# Paths adjusted for running from backend directory
data_dir = os.path.join(os.path.dirname(__file__), 'data')
intents_path = os.path.join(data_dir, 'intents.json')
jobs_path = os.path.join(data_dir, 'jobs.json')
model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')

print(f"Loading Model from {model_path}...")
chatbot = ChatBotModel(intents_path=intents_path, model_path=model_path)
print("Loading Data Manager...")
data_manager = DataManager(jobs_path=jobs_path)

# Train the model on startup
print("Training Model...")
chatbot.train()
print("Model Trained!")

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'message': 'CareerBot API is running!',
        'endpoints': {
            '/chat': 'POST - Send user messages',
            '/status': 'GET - Check server status'
        }
    })

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400

    # 1. Predict Intent
    intent = chatbot.predict_intent(user_message)
    
    # 2. Get Basic Response
    response_text = chatbot.get_response(intent)
    
    # 3. Handle Special Intent: job_search
    data = None
    if intent == 'job_search':
        jobs = data_manager.search_jobs(user_message)
        if jobs:
            data = {'jobs': jobs}
            response_text = f"I found {len(jobs)} job(s) for you!"
        else:
            response_text = "I couldn't find any specific jobs matching your query. Here are some general openings."
            data = {'jobs': data_manager.jobs[:5]}

    return jsonify({
        'intent': intent,
        'message': response_text,
        'data': data
    })

@app.route('/status', methods=['GET'])
def status():
    return jsonify({'status': 'active', 'model': 'Naive Bayes + TF-IDF'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
