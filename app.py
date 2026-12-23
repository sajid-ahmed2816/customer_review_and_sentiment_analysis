import streamlit as st
import joblib
from preprocessing import preprocess_text

# Load trained model and vectorizer
model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("sentiment_vectorizer.pkl")

st.set_page_config(
  page_title="Customer Sentiment Analysis",
  page_icon="💬",
  layout="centered"
)

st.title("Customer Review Sentiment Analysis")
st.write("Enter a customer review below to predict its sentiment.")

review = st.text_area(
  "Customer Review",
  placeholder="Write your review here..."
)

if st.button("Analyze Sentiment"):
  if review.strip():
    processed_review = preprocess_text(review)
    review_vector = vectorizer.transform([processed_review])
    prediction = model.predict(review_vector)[0]
    if prediction == "positive":
      st.success("😊 Positive Sentiment")
    elif prediction == "negative":
      st.error("😞 Negative Sentiment")
    else:
      st.info("😐 Neutral Sentiment")
    st.caption("Processed Review")
    st.code(processed_review)
  else:
    st.warning("Please enter a customer review.")