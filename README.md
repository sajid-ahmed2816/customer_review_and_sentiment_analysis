
# Customer Review Sentiment Analysis Using NLP

## Project Overview

This project focuses on analyzing customer reviews using Natural Language Processing (NLP) and Machine Learning techniques.

The system classifies customer reviews into three sentiment categories:

- Positive
- Negative
- Neutral

It uses text preprocessing, feature extraction, and multiple machine learning algorithms to identify customer sentiment. A Streamlit web application is also developed to allow users to enter customer reviews and receive sentiment predictions.

## Objectives

- Understand and explore customer review data.
- Perform text preprocessing using NLP techniques.
- Analyze sentiment distribution and frequently used words.
- Extract text features using CountVectorizer and TF-IDF.
- Train and compare multiple machine learning models.
- Evaluate models using standard classification metrics.
- Develop an interactive Streamlit application for sentiment prediction.

## Dataset

**Dataset:** Flipkart Product Customer Reviews

**Source:** [Kaggle Dataset](https://www.kaggle.com/datasets/niraliivaghani/flipkart-product-customer-reviews-dataset)

Original Dataset:
- Total Records: 205,052
- Total Columns: 6
- Primary Text Feature: Summary
- Target Column: Sentiment

The dataset contains product information, customer ratings, review summaries, review text, and sentiment labels.

The Summary column was selected as the primary text feature because it contains fewer missing values and provides useful customer feedback.

## Technologies & Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- NLTK
- Scikit-learn
- WordCloud
- Joblib
- Streamlit

## Project Workflow

### 1. Data Collection & Exploration
- Loaded the customer review dataset using Pandas.
- Inspected dataset structure, columns, and data types.
- Analyzed missing values and duplicate records.
- Examined sentiment distribution.

### 2. Text Preprocessing
- Converted text to lowercase.
- Removed punctuation and special characters.
- Normalized whitespace.
- Tokenized text into individual words.
- Removed English stopwords while preserving important negation and intensity words.
- Applied Porter Stemming.
- Removed empty processed reviews.

### 3. Exploratory Data Analysis
- Analyzed sentiment distribution.
- Identified common words in Positive, Negative, and Neutral reviews.
- Generated separate WordCloud visualizations.
- Compared review lengths across sentiment categories.
- Created multiple visualizations using Matplotlib and Seaborn.

### 4. Feature Extraction

Implemented two feature extraction techniques:

- CountVectorizer
- TfidfVectorizer

Both techniques generated 34,716 vocabulary features.

### 5. Model Development

Trained six machine learning models:

| Algorithm | Feature Extraction |
|---|---|
| Multinomial Naive Bayes | CountVectorizer |
| Multinomial Naive Bayes | TF-IDF |
| Logistic Regression | CountVectorizer |
| Logistic Regression | TF-IDF |
| Linear SVM | CountVectorizer |
| Linear SVM | TF-IDF |

### 6. Model Evaluation

Evaluated models using:

- Accuracy
- Macro Precision
- Macro Recall
- Macro F1-score
- Classification Report
- Confusion Matrix

### 7. Practical Implementation

- Saved the selected model and vectorizer using Joblib.
- Created a reusable preprocessing function.
- Developed a Streamlit web application.
- Implemented real-time sentiment prediction.
- Added visual indicators for Positive, Negative, and Neutral predictions.

## Model Performance

| Model | Accuracy | Macro F1 |
|---|---:|---:|
| Naive Bayes + CountVectorizer | 90.36% | 64.37% |
| Naive Bayes + TF-IDF | 87.41% | 55.10% |
| Logistic Regression + CountVectorizer | 93.15% | 76.41% |
| Logistic Regression + TF-IDF | 93.21% | 75.99% |
| SVM + CountVectorizer | 93.04% | 76.19% |
| SVM + TF-IDF | 92.87% | 75.33% |

### Selected Model

Logistic Regression with CountVectorizer was selected based on its highest Macro F1-score of 76.41%.

Logistic Regression with TF-IDF achieved the highest accuracy of 93.21%.

Macro F1-score was considered important because the dataset contains imbalanced sentiment classes.

## Streamlit Application

The application allows users to:

1. Enter a customer review.
2. Preprocess the entered text.
3. Generate a sentiment prediction.
4. View the predicted sentiment.
5. View the processed review text.

Supported predictions:

- 😊 Positive
- 😞 Negative
- 😐 Neutral

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/SoftCr8ors/Customer-Review-Sentiment-Analysis-Using-NLP.git
cd <your-folder-name>
```

### 2. Install Dependencies

```bash
py -m pip install -r requirements.txt
```

### 3. Download NLTK Stopwords

```bash
py -m nltk.downloader stopwords
```

### 4. Run the Streamlit Application

```bash
py -m streamlit run app.py
```

The application will open in your browser.

## Project Structure

```text
task8/
│
├── dataset/
│   └── Dataset-SA.csv
│
├── customer_sentiment_analysis.ipynb
├── preprocessing.py
├── app.py
├── sentiment_model.pkl
├── sentiment_vectorizer.pkl
├── requirements.txt
└── README.md
```

## Limitations

- The dataset contains imbalanced sentiment categories.
- Neutral sentiment is more difficult for the model to identify.
- Sarcasm and mixed emotions can affect prediction accuracy.
- Basic word-based feature extraction techniques have limited contextual understanding.
- Some duplicate reviews contain conflicting sentiment labels.

## Future Improvements

- Experiment with class weighting and resampling techniques.
- Improve preprocessing to preserve meaningful word boundaries.
- Experiment with advanced NLP models such as BERT.
- Implement Aspect-Based Sentiment Analysis.
- Integrate sentiment analysis with customer support systems.

## Conclusion

This project demonstrates an end-to-end customer sentiment analysis workflow using NLP and Machine Learning.

Multiple feature extraction techniques and classification algorithms were implemented and evaluated. Logistic Regression with CountVectorizer achieved the highest Macro F1-score of 76.41%.

A Streamlit application was developed to make sentiment prediction accessible through an interactive user interface.
