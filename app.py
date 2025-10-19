
import streamlit as st
import joblib
import pandas as pd

# Load the trained model
model = joblib.load("model-reg-67130701720.pkl")

# Streamlit app title
st.title("Sales Prediction App")

# Create input fields for the user to enter values for 'youtube', 'tiktok', and 'instagram'
youtube_value = st.number_input("Enter YouTube Spend ($)", min_value=0, step=1, value=50)
tiktok_value = st.number_input("Enter TikTok Spend ($)", min_value=0, step=1, value=50)
instagram_value = st.number_input("Enter Instagram Spend ($)", min_value=0, step=1, value=50)

# Button to trigger prediction
if st.button("Predict Sales"):
    # Create a DataFrame with the user input
    new_data = pd.DataFrame({
        "youtube": [youtube_value],
        "tiktok": [tiktok_value],
        "instagram": [instagram_value]
    })

    # Make prediction using the trained model
    predicted_sales = model.predict(new_data)

    # Display the predicted sales value
    st.write(f"Predicted Sales: ${predicted_sales[0]:,.2f}")
