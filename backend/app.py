"""Optional research endpoint. The extension does not depend on this service."""
import os
from functools import lru_cache
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


@lru_cache(maxsize=1)
def get_model():
    from model.classifier import FakeNewsClassifier
    return FakeNewsClassifier()


class RequestText(BaseModel):
    text: str = Field(min_length=1, max_length=5000)


@app.post("/analyze")
def analyze(req: RequestText):
    if os.getenv("ENABLE_RESEARCH_MODEL") != "1":
        raise HTTPException(503, "Research model disabled.")
    try:
        from utils.preprocess import clean_text
        from utils.explain import explain_prediction
        model = get_model()
        cleaned = clean_text(req.text)
        prediction, score = model.predict(cleaned)
        explanation = explain_prediction(model, cleaned)

        return {
            "prediction": prediction,
            "confidence": score,
            "explanation": explanation
        }
    except Exception as e:
        raise HTTPException(503, "Analysis unavailable.") from e
