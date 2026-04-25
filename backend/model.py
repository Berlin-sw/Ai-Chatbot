import json
import nltk
import pickle
import os
import numpy as np
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

# Download necessary NLTK data
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/wordnet')
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('punkt')
    nltk.download('wordnet')
    nltk.download('stopwords')

lemmatizer = WordNetLemmatizer()
stop_words = set(nltk.corpus.stopwords.words('english'))

def preprocess_text(text):
    # Tokenize
    tokens = nltk.word_tokenize(text.lower())
    # Lemmatize and remove stopwords
    tokens = [lemmatizer.lemmatize(word) for word in tokens if word.isalnum() and word not in stop_words]
    return " ".join(tokens)

class ChatBotModel:
    def __init__(self, intents_path='data/intents.json', model_path='model.pkl'):
        self.intents_path = intents_path
        self.model_path = model_path
        self.pipeline = None
        self.intents = []
        self.load_intents()

    def load_intents(self):
        with open(self.intents_path, 'r') as f:
            data = json.load(f)
            self.intents = data['intents']

    def train(self):
        X = [] # Patterns
        y = [] # Tags

        for intent in self.intents:
            for pattern in intent['patterns']:
                processed = preprocess_text(pattern)
                if processed:
                    X.append(processed)
                    y.append(intent['tag'])

        # Create a pipeline with TF-IDF and Naive Bayes
        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer()),
            ('nb', MultinomialNB())
        ])

        self.pipeline.fit(X, y)
        
        # Save the model
        with open(self.model_path, 'wb') as f:
            pickle.dump(self.pipeline, f)
        print("Model trained and saved successfully.")

    def load_model(self):
        if os.path.exists(self.model_path):
            with open(self.model_path, 'rb') as f:
                self.pipeline = pickle.load(f)
            return True
        return False

    def predict_intent(self, text):
        if self.pipeline is None:
            if not self.load_model():
                self.train()
        
        processed = preprocess_text(text)
        if not processed:
            return "fallback"
            
        # Get probability distribution
        probs = self.pipeline.predict_proba([processed])[0]
        max_prob_idx = np.argmax(probs)
        max_prob = probs[max_prob_idx]
        
        # Confidence threshold
        if max_prob < 0.3:
            return "fallback"
            
        return self.pipeline.classes_[max_prob_idx]

    def get_response(self, tag):
        for intent in self.intents:
            if intent['tag'] == tag:
                import random
                return random.choice(intent['responses'])
        return "I am not sure how to respond to that."

if __name__ == "__main__":
    # Test training
    bot = ChatBotModel(intents_path='backend/data/intents.json', model_path='backend/model.pkl')
    bot.train()
    print(f"Prediction for 'find me jobs': {bot.predict_intent('find me jobs')}")
