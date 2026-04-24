# training file for retraining with updated data

import json
import os
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# AutoTokenizer- Text into numbers , AutoModelForSequenceClassification- Texts
# into categories
import torch

# deep learning library
from torch.utils.data import Dataset  # loads into machine readable dataset
from torch.utils.data import DataLoader  # feeds data in batches
from torch.optim import AdamW  # optimization


class CodewordDataset(Dataset):  # inherits "Dataset" from pytorch library
    def __init__(self, sentences, labels, tokenizer, max_length=32):
        self.sentences = sentences
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_length = max_length

    def __len__(self):
        return len(self.labels)  # length of the data

    def __getitem__(
        self, idx
    ):  # in this func, the index of the sentence is identified for mapping
        encoding = self.tokenizer(
            self.sentences[idx],
            truncation=True,
            padding="max_length",
            max_length=self.max_length,
            return_tensors="pt",
        )
        item = {
            key: val.squeeze(0) for key, val in encoding.items()
        }  # removes extra dimensions for rapid training
        item["labels"] = torch.tensor(
            self.labels[idx]
        )  # maps the codeword to the right label
        return item


def train_simple():
    # loads data
    with open(r"D:\TransMap\translator_data\translator_data\data\data.json") as f:
        data = json.load(f)

    # data.keys() = English sentences, data.values() = codewords
    sentences = list(data.keys())
    codewords = list(data.values())

    # create label mappings
    unique_codewords = list(set(codewords))
    label2id = {
        codeword: i for i, codeword in enumerate(unique_codewords)
    }  # maps sentence to numbers
    id2label = {
        i: codeword for codeword, i in label2id.items()
    }  # reverses numbers into text
    labels = [label2id[codeword] for codeword in codewords]
    # maps codewords to numbers

    print(f"Training data: {len(sentences)} samples")
    print(f"Labels: {unique_codewords}")

    model_name = "bert-base-uncased"  # the uncased reads sentence in lowercase
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSequenceClassification.from_pretrained(
        model_name,
        # defines no.of categories based on the length, if len-5, 5 categories
        num_labels=len(unique_codewords),
        # corresponds which number to be mapped to which sentence/codeword
        id2label=id2label,
        label2id=label2id,
    )

    # Create dataset and dataloader
    dataset = CodewordDataset(sentences, labels, tokenizer)
    dataloader = DataLoader(dataset, batch_size=32, shuffle=True)
    # batch_size refers to data processing at a time.
    # shuffle is used so model does not memorize, instead learn

    # Optimizer Setup
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    # if gpu, cuda which is faster else cpu,thats slow
    model.to(device)
    optimizer = AdamW(model.parameters(), lr=5e-5)
    # learning rate is standard

    # Train
    model.train()
    for epoch in range(5):  # loops training 5 times
        total_loss = 0
        for batch in dataloader:
            optimizer.zero_grad()  # looks for old error gradients
            input_ids = batch["input_ids"].to(
                device
            )  # process the input_ids in cpu/gpu
            attention_mask = batch["attention_mask"].to(device)
            labels = batch["labels"].to(device)

            outputs = model(
                input_ids=input_ids,
                attention_mask=attention_mask,
                labels=labels
            )  # tries to map the labels correctly
            loss = outputs.loss  # calculates mis-matches
            loss.backward()  # backpropogation if any error
            optimizer.step()  # updates internal numbers to reduce error
            total_loss += (
                loss.item()
            )  # adds the error to running epoch for user knowledge

        print(f"Epoch {epoch+1}, Loss: {total_loss:.4f}")

    # Save model
    model_path = "D:/TransMap/translator_data/translator_data/models/modefiles"
    os.makedirs(model_path, exist_ok=True)
    # if does not exit create, else return true
    model.save_pretrained(model_path)
    tokenizer.save_pretrained(model_path)
    # saves model to avoid re-downloading
    print(f"Model saved to {model_path}")


if __name__ == "__main__":
    train_simple()
