import pickle


def load_pipeline():
    with open(r"D:\TransMap\translator_data\translator_data\models\pipeline.pkl", "rb") as f:
        # rb-read binary mode
        classifier = pickle.load(f)
        # restores pipeline object, clr and tf-idf
    return classifier


# takes text and trained model
def predict_codeword(sentence, classifier):
    prediction = classifier.predict([sentence])[0]
    # triggers to predict the sentence and returns the first result
    # from list of codewords
    return prediction
