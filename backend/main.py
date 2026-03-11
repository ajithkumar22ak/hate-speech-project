from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import pickle

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = pickle.load(open("../models/severity_model.pkl", "rb"))
vectorizer = pickle.load(open("../models/vectorizer.pkl", "rb"))

class Comment(BaseModel):
    text: str
@app.post("/predict")
def predict(comment: Comment):
    text_vec = vectorizer.transform([comment.text])
    prediction = model.predict(text_vec)[0]

    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(text_vec)[0]
        confidence = max(probs)
    else:
        confidence = 0.95

    return {
        "severity": prediction,
        "confidence": round(float(confidence), 2)
    }

