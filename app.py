import streamlit as st
import pandas as pd
import joblib
import os

# -----------------------------
# Load trained model and encoder
# -----------------------------
model = joblib.load("eco_model.pkl")
encoder = joblib.load("label_encoder.pkl")

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="EcoHabit AI",
    page_icon="🌱",
    layout="centered"
)

# -----------------------------
# Title
# -----------------------------
st.title("🌱 EcoHabit AI")
st.write("## Hello Abi! My AI Eco Score Predictor 🌍")

st.divider()

# -----------------------------
# User Inputs
# -----------------------------
name = st.text_input("👤 Enter your Name")

transport = st.selectbox(
    "🚗 Select your Transport",
    ["Walking", "Bicycle", "Train", "Bus", "Car"]
)

electricity = st.slider(
    "⚡ Daily Electricity Usage (Hours)",
    0,
    24,
    6
)

plastic = st.slider(
    "🛍️ Plastic Items Used Per Day",
    0,
    10,
    2
)

# -----------------------------
# Predict Button
# -----------------------------
if st.button("🔍 Predict"):

    # Encode transport
    transport_encoded = encoder.transform([transport])[0]

    # Create input dataframe
    input_data = pd.DataFrame({
        "Transport": [transport_encoded],
        "Electricity": [electricity],
        "Plastic": [plastic]
    })

    # Predict Eco Score
    score = int(model.predict(input_data)[0])

    # Keep score between 0 and 100
    score = max(0, min(100, score))

    # -----------------------------
    # Save User History
    # -----------------------------
    new_data = pd.DataFrame({
        "Name": [name],
        "Transport": [transport],
        "Electricity": [electricity],
        "Plastic": [plastic],
        "EcoScore": [score]
    })

    if os.path.exists("user_history.csv"):
        new_data.to_csv(
            "user_history.csv",
            mode="a",
            header=False,
            index=False
        )
    else:
        new_data.to_csv(
            "user_history.csv",
            index=False
        )

    # -----------------------------
    # Display Result
    # -----------------------------
    st.success(f"Hello {name}! 👋")

    st.subheader(f"🌍 Your Eco Score: {score}/100")

    if score >= 90:
        st.success("🌱 Excellent! You are living an eco-friendly lifestyle!")
    elif score >= 70:
        st.info("😊 Good Job! Keep improving your eco habits.")
    elif score >= 50:
        st.warning("⚠️ Average Eco Score. Try reducing electricity and plastic usage.")
    else:
        st.error("🚨 Your Eco Score is low. Start adopting greener habits today!")

    st.balloons()

# -----------------------------
# Prediction History
# -----------------------------
st.markdown("---")
st.subheader("📜 Prediction History")

if os.path.exists("user_history.csv"):
    history = pd.read_csv("user_history.csv")
    st.dataframe(history, use_container_width=True)
else:
    st.info("No prediction history available.")

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("Made with ❤️ using Streamlit & Machine Learning")