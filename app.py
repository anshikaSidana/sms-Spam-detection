import streamlit as st
from utils import preprocess
import joblib

st.title("Spam SMS Detection")
st.write("This is a simple app to detect spam SMS messages using machine learning.")


message = st.text_input("Enter your SMS message here:")
model = joblib.load("spam_detection_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

if st.button("Predict"):
    if message:

        processed_message = preprocess(message)
        vectorized_message = vectorizer.transform([processed_message])
        prediction = model.predict(vectorized_message)
        prediction = "Spam" if prediction[0] == 1 else "Not Spam"
        st.success(f"Processed message: {prediction}")
    else:
        st.error("Please enter a message to predict.")