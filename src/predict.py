import joblib
from src.preprocess import clean_text

# load model
model = joblib.load("model/sentiment_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")

def predict_sentiment(text):

    text = clean_text(text)

    vec = vectorizer.transform([text])

    prediction = model.predict(vec)[0]

    return prediction
