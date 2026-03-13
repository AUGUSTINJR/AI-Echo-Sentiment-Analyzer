from sklearn.model_selection import train_test_split

def create_sentiment(df):

    def label_sentiment(r):

        if r <= 2:
            return "Negative"

        elif r == 3:
            return "Neutral"

        else:
            return "Positive"

    df["sentiment"] = df["rating"].apply(label_sentiment)

    return df


def preprocess_reviews(df,clean_text):

    df["clean_review"] = df["review"].apply(clean_text)

    return df


def split_data(df):

    X = df["clean_review"]

    y = df["sentiment"]

    X_train,X_test,y_train,y_test = train_test_split(
        X,y,test_size=0.2,random_state=42
    )

    return X_train,X_test,y_train,y_test
