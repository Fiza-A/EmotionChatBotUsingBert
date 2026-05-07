import argparse
import ast
import json
import os
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
    DataCollatorWithPadding,
    Trainer,
    TrainingArguments,
)


BASE_MODEL = "bert-base-uncased"
KAGGLE_DATASET = "debarshichanda/goemotions"
DEFAULT_DATA_DIR = Path("data/goemotions")
DEFAULT_OUTPUT_DIR = Path("models/goemotions-bert")

GOEMOTIONS_LABELS = [
    "admiration",
    "amusement",
    "anger",
    "annoyance",
    "approval",
    "caring",
    "confusion",
    "curiosity",
    "desire",
    "disappointment",
    "disapproval",
    "disgust",
    "embarrassment",
    "excitement",
    "fear",
    "gratitude",
    "grief",
    "joy",
    "love",
    "nervousness",
    "optimism",
    "pride",
    "realization",
    "relief",
    "remorse",
    "sadness",
    "surprise",
    "neutral",
]


class GoEmotionsDataset(torch.utils.data.Dataset):
    def __init__(self, texts, labels, tokenizer, max_length=128):
        self.texts = list(texts)
        self.labels = labels.astype("float32")
        self.tokenizer = tokenizer
        self.max_length = max_length

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, index):
        item = self.tokenizer(
            self.texts[index],
            truncation=True,
            max_length=self.max_length,
        )
        item["labels"] = torch.tensor(self.labels[index], dtype=torch.float)
        return item


class WeightedMultiLabelTrainer(Trainer):
    def __init__(self, pos_weight=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.pos_weight = pos_weight

    def compute_loss(self, model, inputs, return_outputs=False, **kwargs):
        labels = inputs.pop("labels")
        outputs = model(**inputs)
        loss_function = torch.nn.BCEWithLogitsLoss(
            pos_weight=self.pos_weight.to(model.device)
        )
        loss = loss_function(outputs.logits, labels)
        return (loss, outputs) if return_outputs else loss


def download_from_kaggle(data_dir):
    data_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "kaggle",
            "datasets",
            "download",
            "-d",
            KAGGLE_DATASET,
            "-p",
            str(data_dir),
            "--unzip",
        ],
        check=True,
    )


def find_data_files(data_dir):
    data_dir = Path(data_dir)
    data_files = sorted(data_dir.rglob("*.csv")) + sorted(data_dir.rglob("*.tsv"))
    if not data_files:
        raise FileNotFoundError(f"No CSV or TSV files found in {data_dir}")
    return data_files


def read_data_file(path):
    if path.suffix.lower() == ".tsv":
        return pd.read_csv(path, sep="\t", header=None)
    return pd.read_csv(path)


def parse_label_indices(value):
    if isinstance(value, str):
        value = value.strip()
        if not value:
            return []
        if value.startswith("["):
            return [int(index) for index in ast.literal_eval(value)]
        return [int(index) for index in value.split(",")]

    if pd.isna(value):
        return []
    return [int(value)]


def labels_from_index_column(df, label_column):
    label_rows = np.zeros((len(df), len(GOEMOTIONS_LABELS)), dtype=int)

    for row_index, value in enumerate(df[label_column]):
        for label_index in parse_label_indices(value):
            if 0 <= label_index < len(GOEMOTIONS_LABELS):
                label_rows[row_index, label_index] = 1

    return label_rows


def load_goemotions(data_dir):
    frames = [read_data_file(path) for path in find_data_files(data_dir)]
    df = pd.concat(frames, ignore_index=True)

    if 0 in df.columns and 1 in df.columns:
        df = df.rename(columns={0: "text", 1: "label_indices", 2: "example_id"})

    text_column = "text" if "text" in df.columns else "comment_text"
    if text_column not in df.columns:
        raise ValueError("Could not find a text column named 'text' or 'comment_text'.")

    df = df.dropna(subset=[text_column])
    df[text_column] = df[text_column].astype(str)
    df = df[df[text_column].str.strip().astype(bool)]

    if "label_indices" in df.columns:
        labels = labels_from_index_column(df, "label_indices")
    elif "labels" in df.columns:
        labels = labels_from_index_column(df, "labels")
    else:
        missing_labels = [label for label in GOEMOTIONS_LABELS if label not in df.columns]
        if missing_labels:
            raise ValueError(f"Missing emotion columns: {missing_labels}")
        labels = df[GOEMOTIONS_LABELS].astype(int).to_numpy()

    texts = df[text_column].to_numpy()
    return texts, labels


def calculate_pos_weight(labels):
    positive = labels.sum(axis=0)
    negative = labels.shape[0] - positive
    positive = np.maximum(positive, 1)
    return torch.tensor(negative / positive, dtype=torch.float)


def compute_metrics(eval_prediction):
    logits, labels = eval_prediction
    probabilities = 1 / (1 + np.exp(-logits))
    predictions = (probabilities >= 0.5).astype(int)

    return {
        "micro_f1": f1_score(labels, predictions, average="micro", zero_division=0),
        "macro_f1": f1_score(labels, predictions, average="macro", zero_division=0),
    }


def tune_thresholds(trainer, eval_dataset, output_dir):
    raw_predictions = trainer.predict(eval_dataset)
    logits = raw_predictions.predictions
    labels = raw_predictions.label_ids
    probabilities = 1 / (1 + np.exp(-logits))

    thresholds = {}
    for label_index, label_name in enumerate(GOEMOTIONS_LABELS):
        best_threshold = 0.5
        best_f1 = -1

        for threshold in np.arange(0.15, 0.76, 0.05):
            predictions = (probabilities[:, label_index] >= threshold).astype(int)
            score = f1_score(labels[:, label_index], predictions, zero_division=0)
            if score > best_f1:
                best_f1 = score
                best_threshold = float(round(threshold, 2))

        thresholds[label_name] = best_threshold

    threshold_path = Path(output_dir) / "thresholds.json"
    with threshold_path.open("w", encoding="utf-8") as file:
        json.dump(thresholds, file, indent=2)


def train(args):
    data_dir = Path(args.data_dir)
    output_dir = Path(args.output_dir)

    if args.download_kaggle:
        download_from_kaggle(data_dir)

    texts, labels = load_goemotions(data_dir)
    train_texts, eval_texts, train_labels, eval_labels = train_test_split(
        texts,
        labels,
        test_size=args.eval_size,
        random_state=42,
    )

    tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)
    id_to_label = {index: label for index, label in enumerate(GOEMOTIONS_LABELS)}
    label_to_id = {label: index for index, label in id_to_label.items()}

    model = AutoModelForSequenceClassification.from_pretrained(
        BASE_MODEL,
        num_labels=len(GOEMOTIONS_LABELS),
        problem_type="multi_label_classification",
        id2label=id_to_label,
        label2id=label_to_id,
    )

    train_dataset = GoEmotionsDataset(train_texts, train_labels, tokenizer, args.max_length)
    eval_dataset = GoEmotionsDataset(eval_texts, eval_labels, tokenizer, args.max_length)

    training_args = TrainingArguments(
        output_dir=str(output_dir),
        learning_rate=args.learning_rate,
        per_device_train_batch_size=args.batch_size,
        per_device_eval_batch_size=args.batch_size,
        num_train_epochs=args.epochs,
        weight_decay=0.01,
        evaluation_strategy="epoch",
        save_strategy="epoch",
        load_best_model_at_end=True,
        metric_for_best_model="macro_f1",
        greater_is_better=True,
        logging_steps=50,
        report_to="none",
    )

    pos_weight = calculate_pos_weight(train_labels)

    trainer = WeightedMultiLabelTrainer(
        pos_weight=pos_weight,
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=eval_dataset,
        tokenizer=tokenizer,
        data_collator=DataCollatorWithPadding(tokenizer),
        compute_metrics=compute_metrics,
    )

    trainer.train()
    trainer.save_model(output_dir)
    tokenizer.save_pretrained(output_dir)
    tune_thresholds(trainer, eval_dataset, output_dir)


def parse_args():
    parser = argparse.ArgumentParser(description="Fine-tune BERT on Kaggle GoEmotions.")
    parser.add_argument("--data-dir", default=str(DEFAULT_DATA_DIR))
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR))
    parser.add_argument("--download-kaggle", action="store_true")
    parser.add_argument("--epochs", type=int, default=4)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--learning-rate", type=float, default=2e-5)
    parser.add_argument("--max-length", type=int, default=128)
    parser.add_argument("--eval-size", type=float, default=0.1)
    return parser.parse_args()


if __name__ == "__main__":
    os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
    train(parse_args())
