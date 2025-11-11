import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load saved model
model = joblib.load("fraud_detection_model.pkl")

# Streamlit App
st.set_page_config(page_title="Credit Card Fraud Detection", page_icon="💳", layout="wide")

st.title("💳 Credit Card Fraud Detection System")
st.write("This app predicts whether a given credit card transaction is **fraudulent** or **legitimate** based on its features.")

st.markdown("---")

# Input Section
st.subheader("🔢 Enter Transaction Details")

# Basic inputs
time = st.number_input("Transaction Time (in seconds)", min_value=0)
amount = st.number_input("Transaction Amount ($)", min_value=0.0, format="%.2f")

st.markdown("### 🧮 Enter PCA Features (V1 - V28)")
cols = st.columns(4)
v_features = []

# Create 4-column grid for V1–V28 inputs
for i in range(1, 29):
    with cols[(i - 1) % 4]:
        value = st.number_input(f"V{i}", value=0.0, step=0.1, format="%.4f")
        v_features.append(value)

# Prediction button
if st.button("🔍 Predict Fraud"):
    try:
        # Arrange inputs in correct order
        input_data = np.array([[time] + v_features + [amount]])
        
        prediction = model.predict(input_data)[0]
        prob = model.predict_proba(input_data)[0][1] if hasattr(model, "predict_proba") else None
        
        st.markdown("---")
        
        if prediction == 1:
            st.error("🚨 **Fraudulent Transaction Detected!**")
            if prob is not None:
                st.write(f"**Fraud Probability:** {prob:.2%}")
        else:
            st.success("✅ **Legitimate Transaction**")
            if prob is not None:
                st.write(f"**Fraud Probability:** {prob:.2%}")
    except Exception as e:
        st.error(f"Error: {e}")
