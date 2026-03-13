from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC

def train_model(X_train,y_train):

    vectorizer = TfidfVectorizer(max_features=5000,ngram_range=(1,2))

    X_train_vec = vectorizer.fit_transform(X_train)

    model = LinearSVC()

    model.fit(X_train_vec,y_train)

    return model,vectorizer
