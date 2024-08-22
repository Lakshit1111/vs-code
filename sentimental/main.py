import streamlit as st
import requests
import pickle
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
import string
import numpy as np

# Load the trained model
with open('sentimental2.pkl', 'rb') as f:
    model = pickle.load(f)

# Load the vectorizer
with open('vector2.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

# Load the stop words
stop_words = set(stopwords.words('english'))

# Create a lemmatizer object
lemmatizer = WordNetLemmatizer()

# Define mapping from sentiment labels to numeric values
global sentiment_mapping
sentiment_mapping = {'Negative':-1, 'Neutral':0, 'Positive':1}

# Function to preprocess the text
def preprocess_text(text):
    # Tokenize the text
    tokens = word_tokenize(text.lower())

    # Remove punctuation and stop words, and lemmatize
    tokens = [lemmatizer.lemmatize(word) for word in tokens if word not in string.punctuation and word.lower() not in stop_words]

    # Join tokens back into a single string
    preprocessed_text = ' '.join(tokens)

    return preprocessed_text

# Function to predict sentiment
def predict_sentiment(text):
    preprocessed_text = preprocess_text(text)
    
    # Vectorize the preprocessed text
    preprocessed_text_vectorized = vectorizer.transform([preprocessed_text])

    # Make prediction
    prediction = model.predict(preprocessed_text_vectorized)
    return prediction[0]

# Function to fetch and process news articles from News API
def fetch_and_process_news_api(word, limit=10):
    url = f'https://newsapi.org/v2/everything?q={word}&apiKey=7dbdeed480064782a355ace53eb33be5&pageSize={limit}'
    response = requests.get(url)
    articles = response.json().get('articles', [])
    texts = []
    sentiments = []
    for article in articles:
        text = article.get('title', '') + " " + article.get('description', '')
        sentiment_value = predict_sentiment(text)
        # sentiment_label = sentiment_mapping.get(sentiment_value, 'Unknown')  # Get corresponding sentiment label
        texts.append(text)
        sentiments.append(sentiment_value)
    return texts, sentiments

# Streamlit UI
def main():
    st.title('Combined Sentiment Analysis Dashboard')
    st.sidebar.title('Navigation')
    selection = st.sidebar.radio("Go to", ["Sentiment Prediction", "News Sentiment Analysis"])

    if selection == "Sentiment Prediction":
        st.header("Sentiment Prediction")
        st.write('Enter some text and I will predict its sentiment!')

        # Input text box
        text_input = st.text_area('Enter text:', '')

        if st.button('Predict'):
            # Make prediction
            if text_input:
                sentiment = predict_sentiment(text_input)
                print(sentiment)
                st.write('Predicted Sentiment:', sentiment)
            else:
                st.write('Please enter some text.')

    elif selection == "News Sentiment Analysis":
        st.header("News Sentiment Analysis")
        st.write('Enter a word and I will analyze the sentiment of news articles related to that word.')

        # Input word
        word = st.text_input('Enter a word:', '')

        if st.button('Analyze Sentiment'):
            if word :
                st.write(f'Fetching and analyzing news related to "{word}"...')
                entries, sentiments = fetch_and_process_news_api(word)
                if entries:
                    st.write('Sentiment analysis results:')
                    total_sentiment = 0
                    for entry, sentiment in zip(entries, sentiments):
                        st.write('Text:', entry)
                        st.write('Sentiment:', sentiment)
                        total_sentiment += sentiment_mapping.get(sentiment , 0) 
                    if(total_sentiment >=1):
                        total_sentiment = 'Positive'
                    elif(total_sentiment == 0):
                        total_sentiment = 'Neutral'
                    else:
                        total_sentiment = 'Negative'
                    st.write('Unique Sentiments:', total_sentiment)
                else:
                    st.write(f'No news related to "{word}" found.')
            else:
                st.write('Please enter a word.')

if __name__ == '__main__':
    main()
