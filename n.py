exp 2
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
text = [
    "It was the best of times",
    "it was the worst of times",
    "it was the age of wisdom",
    "it was the age of foolishness"]
# Count Vectorization
cv = CountVectorizer()
X = cv.fit_transform(text)
print("Vocabulary:", sorted(cv.vocabulary_))
print("Document Vectors:\n", X.toarray())
# New document
new = ["the the the times"]
print("New Vector:\n", cv.transform(new).toarray())
# TF-IDF Vectorization
tfidf = TfidfVectorizer()
T = tfidf.fit_transform(text)
print("TF-IDF Vocabulary:", sorted(tfidf.vocabulary_))
print("IDF Values:", tfidf.idf_)
print("TF-IDF Vector:\n", T[0].toarray())
====================================================================================
#EXP 3 SENTIMENT ANALYSIS
import nltk, re, string, pandas as pd
import kagglehub
from nltk.corpus import stopwords
from collections import Counter
nltk.download('stopwords')
# Load dataset directly from Kaggle
path = kagglehub.dataset_download(
    "lakshmi25npathi/imdb-dataset-of-50k-movie-reviews")
df = pd.read_csv(path + "/IMDB Dataset.csv")
print("Dataset shape:", df.shape)
stop = set(stopwords.words('english'))
def clean_doc(doc):
    words = re.sub(r'[%s]' % re.escape(string.punctuation), '', doc).split()
    return [w.lower() for w in words
            if w.isalpha() and w.lower() not in stop and len(w) > 1]
vocab = Counter()
for review in df['review']:
    vocab.update(clean_doc(review))
print("Vocabulary size:", len(vocab))
print("Top 50 words:", vocab.most_common(50))
tokens = [w for w, c in vocab.items() if c >= 5]
print("Filtered vocabulary size:", len(tokens))
=====================================================================================
#exp 5
!pip -q install transformers
import torch
from transformers import BertTokenizer, BertModel
# Load BERT
tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
model = BertModel.from_pretrained('bert-base-uncased')
model.eval()
# Tokenize text
text = "BERT is a powerful model for natural language processing."
inputs = tokenizer(text, return_tensors='pt')
print("Tokens:", tokenizer.convert_ids_to_tokens(inputs['input_ids'][0]))
# Forward pass and extract embeddings
with torch.no_grad():
    outputs = model(**inputs)
hidden = outputs.last_hidden_state
print("Output Shape:", hidden.shape)
# CLS embedding
cls = hidden[0, 0]
print("CLS Embedding:", cls)
print("Embedding Dimension:", cls.shape[0])
===============================================================================
#EXP 9
import numpy as np
A = np.array([[4, 0, 2],
              [2, 0, 0]])
# Apply SVD
U, S, Vt = np.linalg.svd(A, full_matrices=False)
print("U matrix:")
print(U)
print("Singular values:")
print(S)
print("Vt matrix:")
print(Vt)
# Reconstruct matrix
Sigma = np.diag(S)
reconstructed = U @ Sigma @ Vt
print("Reconstructed Matrix:")
print(reconstructed)
=======================================================================
#exp 10 LSTM
import numpy as np
import tensorflow as tf
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
class LSTMModel:
    def __init__(self, look_back=10):
        self.look_back = look_back
        self.scaler = MinMaxScaler()
    def prepare_data(self, data):
        data = self.scaler.fit_transform(data.reshape(-1, 1))
        X, y = [], []
        for i in range(len(data) - self.look_back):
            X.append(data[i:i+self.look_back])
            y.append(data[i+self.look_back])
        return np.array(X), np.array(y)
    def build_model(self, shape):
        self.model = tf.keras.Sequential([
            tf.keras.layers.LSTM(50, return_sequences=True, input_shape=shape),
            tf.keras.layers.Dropout(0.2),
            tf.keras.layers.LSTM(25),
            tf.keras.layers.Dense(1)])
        self.model.compile(optimizer='adam', loss='mse')
    def train(self, X, y, epochs=50):
        X_train, X_val, y_train, y_val = train_test_split(
            X, y, test_size=0.2)
        return self.model.fit(X_train, y_train,
                              validation_data=(X_val, y_val),
                              epochs=epochs, verbose=1)
    def predict(self, X):
        return self.scaler.inverse_transform(self.model.predict(X))
# Main Execution
np.random.seed(42)
data = np.sin(np.linspace(0, 100, 1010)) + np.random.normal(0, 0.1, 1010)
lstm = LSTMModel()
X, y = lstm.prepare_data(data)
lstm.build_model((X.shape[1], X.shape[2]))
lstm.train(X, y)
predictions = lstm.predict(X[:5])
print("Predictions:", predictions.flatten())



RE-REPLICATION: if a DN fails and some blocks no longer have the required number of replicas, Hadoop automatically creates new replicas on healthy DN
