# Simple RNN Movie Review Sentiment Analysis

## Project Overview

This project uses a **Simple Recurrent Neural Network (Simple RNN)** to perform sentiment analysis on movie reviews.

The model analyzes a movie review and predicts whether its sentiment is **Positive or Negative**.

The project uses Deep Learning techniques and Streamlit to provide an interactive web application for sentiment prediction.

## Objectives

- Understand how Simple RNN works.
- Perform text preprocessing for sentiment analysis.
- Convert text into numerical sequences.
- Train a Simple RNN model for sentiment classification.
- Deploy the trained model using Streamlit.

## Technologies Used

- **Programming Language:** Python
- **Deep Learning Framework:** TensorFlow
- **API:** Keras
- **Libraries:** NumPy, Pandas, Scikit-learn
- **Visualization:** Matplotlib
- **Web Application:** Streamlit
- **Model Storage:** H5

## Model Details

- **Model:** Simple Recurrent Neural Network (Simple RNN)
- **Dataset:** IMDB Movie Reviews Dataset
- **Task:** Binary Sentiment Classification
- **Output Classes:**
  - Positive
  - Negative

## Project Structure

```text
Simple-RNN-Sentiment-Analysis/
│
├── main.py
├── simplernn.ipynb
├── embedding.ipynb
├── prediction.ipynb
├── simple_rnn_imdb.h5
├── requirements.txt
├── .gitignore
└── README.md
```

## Important Files

- **main.py:** Streamlit application for sentiment prediction.
- **simplernn.ipynb:** Notebook containing Simple RNN model development.
- **embedding.ipynb:** Notebook for understanding word embeddings.
- **prediction.ipynb:** Notebook for model predictions.
- **simple_rnn_imdb.h5:** Saved trained model.
- **requirements.txt:** Required Python libraries.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Vedant-Shinde23/Simple-RNN-Sentiment-Analysis.git
```

### 2. Navigate to the Project Folder

```bash
cd Simple-RNN-Sentiment-Analysis
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For macOS/Linux:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application Locally

Execute the following command:

```bash
streamlit run main.py
```

The application will open in your browser.

## Live Application

**Streamlit App:** https://simple-rnn-sentiment-analysis-jvvcslq6qjwljdkmvx899s.streamlit.app

## Features

- Accepts movie reviews as text input.
- Processes text before prediction.
- Uses a trained Simple RNN model.
- Predicts positive or negative sentiment.
- Provides an interactive Streamlit interface.

## Dataset

The project uses the IMDB Movie Reviews Dataset for binary sentiment classification.

The dataset contains movie reviews labelled as positive or negative.

## Learning Outcomes

Through this project, I learned:

- Fundamentals of Recurrent Neural Networks.
- Text preprocessing and tokenization.
- Word embeddings and numerical text representation.
- Sequence padding.
- Sentiment classification using Deep Learning.
- Saving and loading trained models.
- Deploying a Deep Learning application using Streamlit.

## Author

**Vedant Shinde**

GitHub: [Vedant-Shinde23](https://github.com/Vedant-Shinde23)
