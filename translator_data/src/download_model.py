"""
Script to download BERT model and tokenizer for offline use.
Run this once while online, then you can run main.py offline.

This requires internet connection to HuggingFace.
If it fails, use train_sklearn.py instead which works offline!
"""
import sys

print("=" * 60)
print("BERT Model Downloader for Offline Use")
print("=" * 60)
print()
print("This script will download bert-base-uncased from HuggingFace.")
print("Requires internet connection!")
print()

try:
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
    model_name = "bert-base-uncased"
    save_path = r"D:\TransMap\translator_data\translator_data\models\modefiles"
    print(f"Step 1/2: Downloading tokenizer from {model_name}...")
    print("(This may take a few minutes on first run)")
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    tokenizer.save_pretrained(save_path)
    print("Tokenizer saved!")
    print()
    print(f"Step 2/2: Downloading model from {model_name}...")
    print("(This may take several minutes)")
    model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=4)
    model.save_pretrained(save_path)
    print("Model saved!")
    print()
    print(f"SUCCESS: Model files downloaded to {save_path}")
    print("You can now run main.py offline!")
except KeyboardInterrupt:
    print("\n\nDownload cancelled by user.")
    print("Use train_sklearn.py for offline training instead!")
    sys.exit(0)
except Exception as e:
    print()
    print("=" * 60)
    print("DOWNLOAD FAILED!")
    print("=" * 60)
    print(f"Error: {e}")
    print("Possible causes:")
    print("1. No internet connection")
    print("2. HuggingFace server is slow or unavailable")
    print("3. Firewall or proxy blocking the connection")
    print()
    print("RECOMMENDATION:")
    print("Use train_sklearn.py instead - it works completely offline!")
    print("Run: python src/train_sklearn.py")
    print()
    sys.exit(1)