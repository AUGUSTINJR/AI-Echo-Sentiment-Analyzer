#  AI Echo Sentiment Analyzer

AI Echo Sentiment Analyzer is an end-to-end Natural Language Processing (NLP) project that analyzes user reviews and classifies them into **Positive**, **Neutral**, or **Negative** sentiments.

The system includes a **Machine Learning model**, **data preprocessing pipeline**, and an **interactive analytics dashboard** built using Streamlit.

This project demonstrates the complete workflow of a real-world **Data Science / NLP application** from data processing to model deployment.

---

#  Project Features

✅ AI-based sentiment prediction for user reviews
✅ Interactive analytics dashboard
✅ WordCloud keyword visualization
✅ Sentiment trend analysis over time
✅ Platform comparison insights
✅ Location-based sentiment analysis
✅ Negative feedback keyword detection
✅ Machine Learning model integration with Streamlit

---

#  Technologies Used

**Programming Language**

* Python

**Libraries & Frameworks**

* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* WordCloud
* Streamlit

**Machine Learning**

* TF-IDF Vectorization
* Supervised Classification Model

---

#  Project Structure

```
AI_Smartest_Conversational_Partner
│
├── data
│   └── chatgpt_style_reviews_dataset.xlsx
│
├── model
│   ├── sentiment_model.pkl
│   └── vectorizer.pkl
│
├── src
│   ├── __init__.py
│   ├── data_loader.py
│   ├── preprocess.py
│   ├── pipeline.py
│   ├── train_model.py
│   └── predict.py
│
├── notebook
│   └── sentiment_analysis.ipynb
│
├── app.py
├── requirements.txt
└── README.md
```

---

#  Machine Learning Pipeline

The sentiment classification system follows the below pipeline:

```
Dataset
   ↓
Data Cleaning & Text Preprocessing
   ↓
TF-IDF Feature Extraction
   ↓
Machine Learning Model Training
   ↓
Model Serialization (.pkl files)
   ↓
Prediction Module
   ↓
Streamlit Web Application
   ↓
Interactive Sentiment Dashboard
```

---

#  Dashboard Insights

The interactive dashboard provides multiple analytics including:

### 1️⃣ Overall Sentiment Distribution

Shows the count of Positive, Neutral, and Negative reviews.

### 2️⃣ Sentiment vs Rating Analysis

Analyzes the relationship between review ratings and sentiment labels.

### 3️⃣ Sentiment Trend Over Time

Tracks how user sentiment changes across different time periods.

### 4️⃣ Verified Users Sentiment

Compares sentiments between verified and non-verified users.

### 5️⃣ Platform Comparison

Shows how sentiment varies across platforms.

### 6️⃣ Location-based Sentiment

Analyzes sentiment distribution across different locations.

### 7️⃣ Review Length Analysis

Measures average review length per sentiment category.

### 8️⃣ WordCloud Keyword Visualization

Displays commonly used words in reviews for each sentiment.

### 9️⃣ Negative Feedback Keyword Detection

Identifies common negative feedback themes from user reviews.

---

# 🖥️ Running the Application

## 1️⃣ Create Virtual Environment

```
python -m venv venv
```

## 2️⃣ Activate Environment

Windows:

```
venv\Scripts\activate
```

Mac / Linux:

```
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

## 4️⃣ Run Streamlit App

```
streamlit run app.py
```

After running the command, open the browser:

```
http://localhost:8501
```

---

#  Application Pages

###  Sentiment Analyzer

Allows users to input a review and get real-time sentiment prediction.

###  Sentiment Insights Dashboard

Provides interactive visual analytics for sentiment insights.

---

#  Example Use Case

User enters review:

```
"This chatbot is extremely helpful and easy to use"
```

Model prediction:

```
Sentiment: Positive
```

---

#  Future Improvements

* Deep Learning sentiment model (LSTM / Transformers)
* Real-time API for sentiment prediction
* Cloud deployment
* Interactive filters in dashboard
* Automated model retraining pipeline

---

#  Author

**Augustin J R**

Data Science | Machine Learning | AI Development

---

