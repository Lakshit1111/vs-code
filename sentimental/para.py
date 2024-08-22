import streamlit as st
import pickle
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
import string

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

# Streamlit UI for sentiment prediction
def main():
    st.title('Sentiment Prediction App')
    st.write('Enter some text and I will predict its sentiment!')

    # Input text box
    text_input = st.text_area('Enter text:', '')

    if st.button('Predict'):
        # Make prediction
        if text_input:
            sentiment = predict_sentiment(text_input)
            st.write('Predicted Sentiment:', sentiment)
        else:
            st.write('Please enter some text.')

# Run the Streamlit app
if __name__ == '__main__':
    main()
