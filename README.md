# Product Review Sentiment Analysis

Predicts whether a product review is Positive, Neutral or Negative.

## Dataset
Amazon product reviews from Kaggle (568,454 rows before removing duplicates).

## Steps
1. Removed duplicate reviews
2. Labelled reviews from star ratings
3. Visualised the sentiment counts
4. Cleaned the review text
5. Trained a TF-IDF + Logistic Regression model
6. Built a web app with Streamlit

## Results
- Accuracy: 0.82
- F1-score: Positive 0.91, Negative 0.72, Neutral 0.40
- Limitation: the data is unbalanced and Neutral reviews are hard to predict

## How to run
    pip install pandas matplotlib scikit-learn joblib streamlit
    streamlit run app.py
