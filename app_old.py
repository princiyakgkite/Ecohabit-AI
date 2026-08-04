import streamlit as st
import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt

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

    transport_encoded = encoder.transform([transport])[0]

    input_data = pd.DataFrame({
        "Transport": [transport_encoded],
        "Electricity": [electricity],
        "Plastic": [plastic]
    })

    score = int(model.predict(input_data)[0])

    # Keep score between 0 and 100
    score = max(0, min(100, score))

    # Save Prediction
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

    # Display Result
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

    # Statistics
    total_predictions = len(history)
    average_score = round(history["EcoScore"].mean(), 1)
    highest_score = history["EcoScore"].max()
    lowest_score = history["EcoScore"].min()

    # Statistics Cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("👥 Total", total_predictions)
    col2.metric("📊 Average", average_score)
    col3.metric("🏆 Highest", highest_score)
    col4.metric("📉 Lowest", lowest_score)

    st.markdown("---")

    # Prediction Table
    st.dataframe(history, use_container_width=True)

    # -----------------------------
    # Download Button
    # -----------------------------
    csv = history.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Prediction History",
        data=csv,
        file_name="EcoHabitAI_History.csv",
        mime="text/csv"
    )

    # -----------------------------
    # Eco Score Trend
    # -----------------------------
    st.subheader("📈 Eco Score Trend")

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(
        history["EcoScore"],
        marker="o"
    )

    ax.set_xlabel("Prediction Number")
    ax.set_ylabel("Eco Score")
    ax.set_title("Eco Score History")

    st.pyplot(fig)

else:
    st.info("No prediction history available.")

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("Made with ❤️ using Streamlit & Machine Learning")