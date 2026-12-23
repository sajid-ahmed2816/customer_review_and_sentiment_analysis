
# Project Report
## Customer Review Sentiment Analysis Using NLP

### 1. Introduction

Customer feedback plays an important role in understanding customer satisfaction and product quality. Analyzing thousands of customer reviews manually can be time-consuming.

Natural Language Processing (NLP) provides techniques to process and analyze textual data automatically.

This project implements a machine learning-based sentiment analysis system that classifies customer reviews into Positive, Negative, and Neutral categories.

### 2. Project Objectives

The main objectives were:

- Explore and understand customer review data.
- Apply NLP preprocessing techniques.
- Perform Exploratory Data Analysis.
- Convert textual data into numerical features.
- Train multiple machine learning classifiers.
- Evaluate and compare model performance.
- Develop a practical sentiment prediction application.

### 3. Dataset Description

The Flipkart Product Customer Reviews dataset was obtained from Kaggle.

Original dataset dimensions:
- Records: 205,052
- Columns: 6

The dataset includes:
- Product Name
- Product Price
- Rating
- Review
- Summary
- Sentiment

The Summary column was selected as the primary text input because it contained significantly fewer missing values than the Review column.

The Sentiment column was used as the target variable.

### 4. Data Preprocessing

The following preprocessing operations were performed:

1. Removed malformed records and records with missing summaries.
2. Converted text into lowercase.
3. Removed punctuation and special characters.
4. Normalized extra whitespace.
5. Applied tokenization.
6. Removed common English stopwords while preserving important words such as not, no, never, and very.
7. Applied Porter Stemming.
8. Removed empty processed reviews.

The final processed dataset contained 205,026 records.

### 5. Exploratory Data Analysis

The sentiment distribution was analyzed.

| Sentiment | Percentage |
|---|---:|
| Positive | 81.24% |
| Negative | 13.77% |
| Neutral | 4.99% |

The dataset was found to be imbalanced, with Positive reviews representing the majority.

Separate word frequency analyses and WordCloud visualizations were created for each sentiment category.

Review length analysis showed:

| Sentiment | Average Review Length |
|---|---:|
| Positive | 7.34 words |
| Negative | 10.75 words |
| Neutral | 6.34 words |

Negative reviews had the highest average length.

### 6. Feature Extraction

Two text feature extraction methods were implemented:

**CountVectorizer**

Converted customer text into numerical word occurrence counts.

**TF-IDF**

Assigned numerical weights to words based on their frequency and distribution across documents.

Both techniques generated 34,716 vocabulary features.

### 7. Model Development

Three classification algorithms were trained:

- Multinomial Naive Bayes
- Logistic Regression
- Linear Support Vector Machine (SVM)

Each algorithm was trained using both CountVectorizer and TF-IDF features, resulting in six trained models.

The dataset was divided into training and testing sets using StratifiedGroupKFold to preserve sentiment distribution and avoid placing identical processed reviews in both sets.

### 8. Model Evaluation

The models were evaluated using Accuracy, Macro Precision, Macro Recall, and Macro F1-score.

| Model | Accuracy | Macro Precision | Macro Recall | Macro F1 |
|---|---:|---:|---:|---:|
| NB + CountVectorizer | 90.36% | 81.08% | 60.89% | 64.37% |
| NB + TF-IDF | 87.41% | 87.78% | 50.41% | 55.10% |
| LR + CountVectorizer | 93.15% | 80.72% | 73.80% | 76.41% |
| LR + TF-IDF | 93.21% | 83.51% | 72.30% | 75.99% |
| SVM + CountVectorizer | 93.04% | 80.11% | 73.90% | 76.19% |
| SVM + TF-IDF | 92.87% | 82.42% | 71.85% | 75.33% |

Logistic Regression with TF-IDF achieved the highest accuracy of 93.21%.

Logistic Regression with CountVectorizer achieved the highest Macro F1-score of 76.41% and was selected as the final model.

### 9. Class-wise Evaluation

The selected model achieved the following class-wise results:

| Sentiment | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Positive | 0.96 | 0.98 | 0.97 |
| Negative | 0.85 | 0.85 | 0.85 |
| Neutral | 0.62 | 0.39 | 0.48 |

The model performed better on Positive and Negative reviews than Neutral reviews.

Neutral sentiment had the lowest recall, indicating that the model struggled to identify many Neutral reviews correctly.

This limitation is partly associated with the imbalanced dataset.

### 10. Practical Implementation

The selected Logistic Regression model and fitted CountVectorizer were saved using Joblib.

A reusable preprocessing function was developed in preprocessing.py.

A Streamlit application was created to allow users to enter customer reviews and receive sentiment predictions.

The application supports all three sentiment categories and displays the processed review text.

### 11. Challenges and Limitations

Some challenges identified during development include:

- Imbalanced sentiment distribution.
- Duplicate reviews with conflicting sentiment labels.
- Difficulty identifying Neutral sentiment.
- Sarcasm and mixed emotions.
- Limited contextual understanding of word-based feature extraction techniques.

### 12. Conclusion

The project successfully demonstrates an end-to-end NLP sentiment analysis workflow.

Text preprocessing, exploratory data analysis, feature extraction, machine learning model training, and evaluation were implemented.

Six model configurations were compared, and Logistic Regression with CountVectorizer was selected based on its Macro F1-score of 76.41%.

Finally, a Streamlit application was developed to demonstrate practical sentiment prediction.

The project provided practical experience with NLP fundamentals, text classification, machine learning evaluation, and application development.
