# CareerBot AI - Job Search Chatbot

CareerBot is a modern, AI-powered career assistant designed to help users find job opportunities, get career advice, and prepare for interviews. It features a sleek, ChatGPT-inspired interface and a machine learning backend for intent classification and job matching.

## 🚀 Features

- **Intent Prediction**: Understands user queries using Natural Language Processing (NLP).
- **Smart Job Search**: Filters and matches jobs based on title, location, and skills.
- **Modern UI**: A premium, responsive interface built with React and Framer Motion.
- **Real-time Interaction**: Fast response times with a Flask-based backend.

---

## 🏗️ Project Structure

```text
Ai Chatbot/
├── backend/            # Flask Server & AI Model
│   ├── app.py          # API Endpoints & Core Logic
│   ├── model.py        # ML Model (Naive Bayes + TF-IDF)
│   ├── data_manager.py # Job Search & Filtering
│   ├── data/           # JSON data (Intents & Jobs)
│   └── requirements.txt
├── frontend/           # React Application
│   ├── src/            # Components & Logic
│   ├── public/         # Assets
│   └── package.json
└── README.md
```

---

## 🧠 Algorithms & Technologies

### 1. Natural Language Processing (NLP)
The chatbot uses the **NLTK** library for text preprocessing:
- **Tokenization**: Breaking sentences into individual words.
- **Lemmatization**: Reducing words to their base form (e.g., "running" -> "run").
- **Stopword Removal**: Filtering out common words (e.g., "the", "is") that don't add meaning.

### 2. Machine Learning Model
The intent classification is powered by **Scikit-Learn**:
- **Feature Extraction**: **TF-IDF (Term Frequency-Inverse Document Frequency)** is used to convert text into numerical vectors, highlighting the most important words in a query.
- **Classification Algorithm**: **Multinomial Naive Bayes (MNB)**. This probabilistic algorithm is highly efficient for text classification tasks like intent detection.
- **Pipeline**: A Scikit-learn Pipeline is used to bundle preprocessing and classification into a single workflow.

### 3. Job Search Logic
- **Keyword Matching**: A custom `DataManager` extracts entities (like "Pune" or "Developer") from the user query to filter the job database.

---

## 🛠️ Key Functions

### Backend (`backend/`)
- `preprocess_text(text)`: Cleans input by removing punctuation, converting to lowercase, and lemmatizing.
- `ChatBotModel.predict_intent(text)`: Uses the trained MNB model to determine what the user wants (e.g., `job_search`, `greeting`, `goodbye`).
- `DataManager.search_jobs(query)`: Iterates through the job list and matches keywords against titles, locations, and skills.

### Frontend (`frontend/`)
- `sendMessage(text)`: Handles asynchronous communication with the Flask API using **Axios**.
- `AnimatePresence`: Provides smooth entry/exit animations for chat bubbles using **Framer Motion**.

---

## 🏁 Getting Started

### 1. Prerequisites
- Python 3.8+
- Node.js & npm

### 2. Setup Backend
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### 3. Setup Frontend
```bash
cd frontend
npm install
npm run dev
```

---

## 📜 License
This project is open-source and available under the [MIT License](LICENSE).
