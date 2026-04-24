import json
from sentence_transformers import SentenceTransformer

'''the sentencetransformers are libraries, helps to convert into
numerical vectors
'''

def load_codewords(path=r"D:\TransMap\translator_data\translator_data\data\data.json"):
    with open(path) as f:
        codeword_dict = json.load(f)
    return codeword_dict


# model_name is used for sentence embeddings
def prepare_embeddings(codeword_dict, model_name="all-MiniLM-L6-v2"):
    model = SentenceTransformer(model_name)
    # loads the embedded as numerical values
    sentence_dis = list(codeword_dict.values())
    # gives description of codeword_dict and stores them as lists
    word_embeddings = model.encode(sentence_dis, convert_to_tensor=True)
    # encodes into numerical values
    return model, sentence_dis, word_embeddings

print("Preprocessed the data")
