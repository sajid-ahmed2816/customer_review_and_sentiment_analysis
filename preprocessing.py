import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

stop_words = set(stopwords.words("english"))
important_words = {
  "not", "no", "never", "very", "just", "so", "don"
}

stop_words = stop_words - important_words
stemmer = PorterStemmer()


def preprocess_text(text):
  text = text.lower()
  text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
  text = " ".join(text.split())
  tokens = text.split()
  tokens = [
    word for word in tokens
    if word not in stop_words
  ]
  tokens = [
    stemmer.stem(word)
    for word in tokens
  ]
  return " ".join(tokens)