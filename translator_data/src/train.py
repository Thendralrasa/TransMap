# initial training of the model

import json
from transformers import AutoTokenizer
from transformers import Trainer, TrainingArguments
from transformers import AutoModelForSequenceClassification
import torch
from torch.utils.data import Dataset


class CodewordDataset(Dataset):
    def __init__(self, encodings, labels):
        self.encodings = encodings
        self.labels = labels

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, idx):
        item = {
            key: torch.tensor(val[idx]) for key, val in self.encodings.items()
            }
        item["labels"] = torch.tensor(self.labels[idx])
        return item


def train_classifier():
    with open(r"D:\TransMap\translator_data\translator_data\data\data.json") as f:
        data = json.load(f)

    sentences = list(data.keys())
    labels = list(data.values())

    label2id = {label: i for i, label in enumerate(labels)}
    id2label = {i: label for label, i in label2id.items()}

    model_name = "bert-base-uncased"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    encodings = tokenizer(sentences, truncation=True, padding=True)

    dataset = CodewordDataset(encodings, [label2id[label] for label in labels])

    model = AutoModelForSequenceClassification.from_pretrained(
        model_name,
        num_labels=len(labels),
        id2label=id2label,
        label2id=label2id
    )

    training_args = TrainingArguments(
        output_dir="D:/TransMap/translator_data/translator_data/models/modefiles",
        num_train_epochs=3,
        per_device_train_batch_size=8,
        save_strategy="epoch"
    )

    trainer = Trainer(model=model, args=training_args, train_dataset=dataset)

    trainer.train()
    model.save_pretrained(
        "D:/TransMap/translator_data/translator_data/models/modefiles"
        )
    tokenizer.save_pretrained(
        "D:/TransMap/translator_data/translator_data/models/modefiles"
        )
    print("Model trained and saved successfully!")


if __name__ == "__main__":
    train_classifier()
