# frontend/app.py

import streamlit as st
import requests

st.title("💊 Smart Drug Interaction System")

text = st.text_area("Enter Prescription or Drug Details:")
age = st.slider("Patient Age", 1, 100, 30)

if st.button("Analyze"):
    response = requests.post(
        "http://localhost:8000/analyze",  # Make sure FastAPI is running
        json={"text": text, "age": age}
    )
    result = response.json()

    st.subheader("🧠 Extracted Drugs")
    st.write(result["extracted"])

    st.subheader("⚠️ Drug Interactions")
    st.write(result["interactions"])

    st.subheader("📏 Recommended Dosage")
    st.write(result["dosages"])

    st.subheader("🔁 Safer Alternatives")
    st.write(result["alternatives"])
