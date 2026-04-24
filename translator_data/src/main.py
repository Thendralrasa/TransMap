from evaluation import load_pipeline, predict_codeword

if __name__ == "__main__":
    classifier = load_pipeline()
    user_sentence = input("Enter an English sentence: ")
    codeword = predict_codeword(user_sentence.lower(), classifier)
    print(f"Codeword: {codeword}")
