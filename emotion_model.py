from pathlib import Path
import json

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer


LOCAL_MODEL_DIR = Path("models/goemotions-bert")
FALLBACK_MODEL = "SamLowe/roberta-base-go_emotions"


class EmotionDetector:
    def __init__(self, model_path=LOCAL_MODEL_DIR):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model_name = str(model_path) if Path(model_path).exists() else FALLBACK_MODEL
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(self.model_name)
        self.model.to(self.device)
        self.model.eval()
        self.thresholds = self._load_thresholds(model_path)

        config = self.model.config
        self.id_to_label = {
            int(index): label.lower()
            for index, label in config.id2label.items()
        }

    def _load_thresholds(self, model_path):
        threshold_path = Path(model_path) / "thresholds.json"
        if threshold_path.exists():
            with threshold_path.open("r", encoding="utf-8") as file:
                return json.load(file)
        return {}

    def predict(self, text, default_threshold=0.25, top_k=3):
        encoded = self.tokenizer(
            text,
            truncation=True,
            padding=True,
            max_length=128,
            return_tensors="pt",
        )
        encoded = {key: value.to(self.device) for key, value in encoded.items()}

        with torch.no_grad():
            logits = self.model(**encoded).logits[0]
            probabilities = torch.sigmoid(logits)

        ranked = torch.argsort(probabilities, descending=True).tolist()
        predictions = []

        for index in ranked[:top_k]:
            label = self.id_to_label[index]
            score = float(probabilities[index].cpu())
            threshold = self.thresholds.get(label, default_threshold)
            if score >= threshold or not predictions:
                predictions.append({"emotion": label, "score": score})

        return predictions

    @property
    def is_using_local_model(self):
        return self.model_name == str(LOCAL_MODEL_DIR)
