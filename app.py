import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# import prediction function
from src.predict import predict_sentiment

page = st.sidebar.selectbox(
    "Select Page",
    ["Sentiment Analyzer", "Sentiment Insights Dashboard"]
)

if page == "Sentiment Analyzer":

    st.title(" AI Echo Sentiment Analyzer")

    st.write("Enter a review to predict sentiment")

    review = st.text_area("Enter your review")

    if st.button("Analyze"):

        if review.strip() == "":
            st.warning("Please enter a review")
        else:

            sentiment = predict_sentiment(review)

            st.success(f"Predicted Sentiment: **{sentiment}**")


elif page == "Sentiment Insights Dashboard":

    st.title(" Sentiment Analysis Insights Dashboard")

    # Load dataset
    df = pd.read_excel("data/chatgpt_style_reviews_dataset.xlsx")

    # Create sentiment label
    def sentiment_label(r):

        if r <= 2:
            return "Negative"
        elif r == 3:
            return "Neutral"
        else:
            return "Positive"

    df["sentiment"] = df["rating"].apply(sentiment_label)

    # Fix date parsing issue
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    df = df.dropna(subset=["date"])

    # Review length
    df["review_length"] = df["review"].astype(str).apply(len)


    st.subheader(" Key Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Reviews", len(df))
    col2.metric("Average Rating", round(df["rating"].mean(), 2))
    col3.metric("Positive Reviews", len(df[df["sentiment"] == "Positive"]))

    st.divider()


    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Overall Sentiment Distribution")

        st.bar_chart(df["sentiment"].value_counts())

    with col2:

        st.subheader("Sentiment vs Rating")

        fig, ax = plt.subplots()

        sns.countplot(x="rating", hue="sentiment", data=df)

        st.pyplot(fig)


    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Sentiment Trend Over Time")

        trend = df.groupby(df["date"].dt.to_period("M"))["rating"].mean()

        trend.index = trend.index.astype(str)

        st.line_chart(trend)

    with col2:

        st.subheader("Verified Users Sentiment")

        verified = pd.crosstab(df["verified_purchase"], df["sentiment"])

        st.bar_chart(verified)


    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Platform Comparison")

        platform = pd.crosstab(df["platform"], df["sentiment"])

        st.bar_chart(platform)

    with col2:

        st.subheader("Sentiment by Location")

        location = pd.crosstab(df["location"], df["sentiment"])

        st.bar_chart(location)


    st.subheader("Review Length vs Sentiment")

    length_data = df.groupby("sentiment")["review_length"].mean()

    st.bar_chart(length_data)


    st.subheader(" Sentiment Keywords")

    sentiment_choice = st.selectbox(
        "Select Sentiment",
        ["Positive", "Negative", "Neutral"]
    )

    text = " ".join(df[df["sentiment"] == sentiment_choice]["review"].astype(str))

    wc = WordCloud(width=900, height=400).generate(text)

    fig, ax = plt.subplots()

    ax.imshow(wc)

    ax.axis("off")

    st.pyplot(fig)


    st.subheader(" Negative Feedback Keywords")

    negative_text = " ".join(df[df["sentiment"] == "Negative"]["review"].astype(str))

    from sklearn.feature_extraction.text import CountVectorizer

    vectorizer = CountVectorizer(stop_words="english", max_features=20)

    X = vectorizer.fit_transform([negative_text])

    words = vectorizer.get_feature_names_out()

    counts = X.toarray().sum(axis=0)

    theme_df = pd.DataFrame({
        "word": words,
        "count": counts
    })

    st.bar_chart(theme_df.set_index("word"))
