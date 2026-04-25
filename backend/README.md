# CareerBot Backend

The backend of CareerBot is a Flask-based API that handles intent classification and job search logic using Machine Learning and NLP.

## 🧠 AI & Algorithms

### 1. Intent Classification
We use a **Multinomial Naive Bayes** classifier paired with **TF-IDF vectorization** to determine user intent.

- **Preprocessing (`model.py`)**: 
  - Tokenization & Lemmatization via `nltk`.
  - Custom stopword filtering.
- **Vectorization**: `TfidfVectorizer` converts text into numerical importance scores.
- **Model**: `MultinomialNB` predicts the most likely "tag" (e.g., `greeting`, `job_search`, `goodbye`).
- **Confidence Scoring**: Only responds if the prediction confidence is above a certain threshold (e.g., 0.3), otherwise falls back to a default response.

### 2. Job Matching (`data_manager.py`)
A keyword-based extraction system that:
- Identifies locations, roles, and skills from the user's message.
- Filters a JSON database (`data/jobs.json`) to find the most relevant matches.

## 🛠️ API Endpoints

- **`GET /`**: Welcome message and status.
- **`POST /chat`**: The main endpoint. Accepts `{ "message": "user text" }` and returns intent, response text, and any matched job data.
- **`GET /status`**: Returns the current status of the model and server.

## 🚀 Running the Backend

1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the server:
   ```bash
   python app.py
   ```

## 🏋️ Training the Model
To retrain the model with new data in `data/intents.json`, run:
```bash
python train_model.py
```
This will regenerate the `model.pkl` file.
