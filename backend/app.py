from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from model.classifier import FakeNewsClassifier
from utils.preprocess import clean_text
from utils.explain import explain_prediction
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
model = FakeNewsClassifier()

origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RequestText(BaseModel):
    text: str

@app.post("/analyze")
async def analyze(req: RequestText):
    try:
        cleaned = clean_text(req.text)
        prediction, score = model.predict(cleaned)
        explanation = explain_prediction(model, cleaned)

        return {
            "prediction": prediction,
            "confidence": score,
            "explanation": explanation
        }
    except Exception as e:
        raise HTTPException(500, f"Model error: {e}")
