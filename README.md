# 🧠 End-To-End NLP – Sentiment Analysis API

An **End-to-End Natural Language Processing (NLP) API** built with **FastAPI** that allows training and serving a **Sentiment Analysis model**.  
The system supports training new models dynamically and performing predictions using a REST API secured with an API key.

---

## 🚀 Features

- ✅ Train sentiment classification models dynamically  
- ✅ Predict sentiment for input text  
- ✅ Model evaluation and status tracking  
- ✅ Persistent model storage  
- ✅ API key authentication  
- ✅ Background training using threading  
- ✅ TF-IDF + Logistic Regression pipeline  

---

## 🛠️ Tech Stack

- FastAPI
- Scikit-learn
- TF-IDF Vectorizer
- Logistic Regression
- Joblib
- Pydantic
- Python Dotenv
- Uvicorn

---

## 📂 Project Structure

```json
End-To-End-NLP
│
├── main.py # FastAPI entry point
├── requirements.txt # Project dependencies
├── .env.example # Environment variables template
├── .env # Environment variables (user defined)
│
└── src
├── controllers
│ └── NLPTrainer.py # Model training & prediction logic
│
├── helpers
│ └── config.py # Environment & configuration loader
│
├── models
│ ├── request.py # API request schemas
│ └── response.py # API response schemas
│
└── assets
└── storage # Saved models & training status
```


---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone <repo-url>
cd End-To-End-NLP
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

Windows
```bash
venv\Scripts\activate
```

Linux / Mac
```bash
source venv/bin/activate
```
---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure Environment Variables

Copy .env.example to .env
```bash
cp .env.example .env
```

Update .env file:

```json
APP_NAME="Sentiment Analysis"
VERSION="1.0.0"
SECRET_API_KEY="YourSecretKey"
```
---

## ▶️ Running the Application

```bash
uvicorn main:app --reload
```

API will run at:
```bash
http://127.0.0.1:8000
```
Swagger Documentation:
```bash
http://127.0.0.1:8000/docs
```

---

## 🔐 Authentication

All endpoints require an API key.

Add header:
```bash
X-API-Key: YourSecretKey
```

---

## 📡 API Endpoints
### 🏥 Health Check

GET /

Returns application information.

---
### 📊 Model Status

GET /status

Returns:

- Model status

- Available classes

- Evaluation metrics

---
### 🎓 Train Model

POST /train

Train a new NLP model.

Request Body

```json
{
  "texts": ["I love this product", "This is terrible"],
  "labels": ["positive", "negative"]
}
```
---

### 🔍 Predict Sentiment

POST /predict

Predict sentiment for a single text.

Request Body
```json
{
  "text": "This product is amazing"
}
```

---

## 🧠 Model Pipeline

The model uses:

- TF-IDF Vectorization

 - N-grams: 1–2

 - English stop word removal

- Logistic Regression Classifier

---

## 💾 Model Storage

Saved inside:
```bash
src/assets/storage
```

Includes:

- model.pkl → Trained model

- model_status.json → Training status & evaluation

---

## 📈 Evaluation Metrics

The system automatically generates:

- Precision

- Recall

- F1-score

- Support

Stored in model_status.json.

---

## 🧪 Example CURL Requests
Train Model
```bash
curl -X POST "http://127.0.0.1:8000/train" \
-H "X-API-Key: YourSecretKey" \
-H "Content-Type: application/json" \
-d '{"texts":["good","bad"],"labels":["positive","negative"]}'
```

Predict
```bash
curl -X POST "http://127.0.0.1:8000/predict" \
-H "X-API-Key: YourSecretKey" \
-H "Content-Type: application/json" \
-d '{"text":"great service"}'
```
---

## ⚠️ Notes

- Training runs asynchronously in background threads.

- Prediction is unavailable until training completes.

- Model automatically persists after training.

---

## 👨‍💻 Author

**Waleed Ebrahem Mohamed**
[LinkedIn](https://www.linkedin.com/in/waleed-ebrahem-46624a1b2/) 