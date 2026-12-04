import re
import re
import joblib
import streamlit as st

model = joblib.load("sentiment_model.pkl")

st.title("Product Review Sentiment Analyzer")
review = st.text_area("Type a product review:")

if st.button("Check sentiment"):
    if review.strip():
        text = review.lower()
        text = re.sub(r"<.*?>", " ", text)
        text = re.sub(r"[^a-z\s]", " ", text)
        result = model.predict([text])[0]
        st.subheader("Result: " + result)
    else:
        st.warning("Please type a review first.")
