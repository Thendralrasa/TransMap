import json
from sklearn.feature_extraction.text import TfidfVectorizer

# converts text to numerical values
from sklearn.linear_model import LogisticRegression

# classification technique to categorize texts
from sklearn.pipeline import Pipeline  # ordered process
import pickle  # saves objects to a file
import os


def train_sklearn():
    # loads data
    with open("D:/TransMap/translator_data/translator_data/data/data.json") as f:
        data = json.load(f)

    # data.keys() = English sentences, data.values() = codewords
    sentences = list(data.keys())
    codewords = list(data.values())

    print(f"Training data: {len(sentences)} samples")
    print(f"Sentences: {sentences}")
    print(f"Codewords: {codewords}")

    # Create and train pipeline
    pipeline = Pipeline(
        [
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
            # tfidf looks at data each words but in pairs (1,2)
            ("clf", LogisticRegression(max_iter=1000)),
            # groups words and loops for accuracy
        ]
    )

    pipeline.fit(sentences, codewords)
    # trains model,sentence as input and codeword as output
    print("Training complete!")

    # Save model
    model_dir = "D:/TransMap/translator_data/translator_data/models"
    model_path = os.path.join(model_dir, "pipeline.pkl")
    with open(model_path, "wb") as f:  # wb-write binary mode
        pickle.dump(pipeline, f)
    print(f"Model saved to {model_path}")


if __name__ == "__main__":
    train_sklearn()
