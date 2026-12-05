import streamlit as st
import pandas as pd
import numpy as np
import joblib

model = joblib.load("fraud_detection_model.pkl")

st.title("Fraud Detection App")

st.markdown("This app predicts whether a transaction is fraudulent or not based on the input features.")

st.divider()

transaction_type = st.selectbox("Transaction Type", ["Payment", "Transfer", "Cash Out", "Debit", "Credit"])

amount = st.number_input("Transaction Amount", min_value=0.0, value=1000.0)

oldbalanceOrg = st.number_input("Old Balance (sender)", min_value=0.0, value=10000.0)
newbalanceOrig = st.number_input("New Balance (sender)", min_value=0.0, value=9000.0)
oldbalanceDest = st.number_input("Old Balance (receiver)", min_value=0.0, value=5000.0)
newbalanceDest = st.number_input("New Balance (receiver)", min_value=0.0, value=6000.0)

if st.button("Predict"):

    input_data = pd.DataFrame({
        "type": [transaction_type],
        "amount": [amount],
        "oldbalanceOrg": [oldbalanceOrg],
        "newbalanceOrig": [newbalanceOrig],
        "oldbalanceDest": [oldbalanceDest],
        "newbalanceDest": [newbalanceDest]
    })

    prediction = model.predict(input_data)

    st.subheader(f"Prediction Result : {int(prediction[0])}")
    if prediction == 1:
        st.error("The transaction is predicted to be FRAUDULENT.")
    else:
        st.success("The transaction is predicted to be LEGITIMATE.")