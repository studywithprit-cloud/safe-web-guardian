import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer
import torch.nn.functional as F

class FakeNewsClassifier:
    def __init__(self):
        self.tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")
        self.model = AutoModelForSequenceClassification.from_pretrained("./backend/model/model.pt")

    def predict(self, text):
        inputs = self.tokenizer(text, return_tensors="pt", truncation=True)
        outputs = self.model(**inputs)
        probs = F.softmax(outputs.logits, dim=1)

        score = float(probs[0][1])
        label = "FAKE" if score > 0.5 else "REAL"

        return label, score
