
# Step 1: Import Libraries
import streamlit as st
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing import sequence
from tensorflow.keras.preprocessing.text import text_to_word_sequence
from tensorflow.keras.models import load_model

# Step 2: Load IMDB Word Index
word_index = imdb.get_word_index()

# Step 3: Load Trained Model
model = load_model("simple_rnn_imdb.h5", compile=False)

# Step 4: Preprocess User Input
def preprocess_text(text):

    # Convert text into words
    words = text_to_word_sequence(text)

    # Start token + word encoding
    encoded_review = [1] + [
        word_index[word] + 3 if word in word_index else 2
        for word in words
    ]

    # Padding or truncating to 500 words
    padded_review = sequence.pad_sequences(
        [encoded_review],
        maxlen=500
    )

    return padded_review

# Step 5: Streamlit Application
st.title("IMDB Movie Review Sentiment Analysis")

st.write(
    "Enter a movie review to classify it as Positive or Negative."
)

# User input
user_input = st.text_area("Enter Movie Review")

if st.button("Classify"):

    if user_input.strip():

        # Preprocess input
        preprocessed_input = preprocess_text(user_input)

        # Make prediction
        prediction = model.predict(preprocessed_input)

        score = float(prediction[0][0])

        sentiment = "Positive" if score > 0.5 else "Negative"

        # Display result
        st.subheader(f"Sentiment: {sentiment}")
        st.write(f"Prediction Score: {score:.4f}")

    else:
        st.warning("Please enter a movie review.")
