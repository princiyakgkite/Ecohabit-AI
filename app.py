import streamlit as st
import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt


# -----------------------------
# Load Model
# -----------------------------
model = joblib.load("eco_model.pkl")
encoder = joblib.load("label_encoder.pkl")


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="EcoHabit AI",
    page_icon="🌱",
    layout="wide"
)


# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>
.stApp {
    background-color: #F5FFF5;
}

/* Force text color */
h1, h2, h3, p, label, div {
    color: #0b3d0b !important;
}

/* Buttons */
div.stButton > button {
    background-color: #28a745;
    color: white !important;
    border-radius: 10px;
    font-size: 18px;
    font-weight: bold;
}

/* Input labels */
[data-testid="stTextInput"] label,
[data-testid="stSelectbox"] label,
[data-testid="stSlider"] label {
    color: #0b3d0b !important;
}
</style>
""", unsafe_allow_html=True)


# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    # Professional Homepage Header
    st.markdown(
        """
        <div style="text-align:center;">
            <h1 style="font-size:48px; margin-bottom:0;">
                🌱 EcoHabit AI
            </h1>

            <h3 style="color:#2E7D32;">
                Smarter Habits, Greener Future 🌍
            </h3>

            <p style="font-size:18px;">
                AI-powered eco lifestyle analysis that helps you understand
                your daily habits and make greener choices.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.write("### Features")
    st.write("✅ Eco Score Prediction")
    st.write("✅ Prediction History")
    st.write("✅ Statistics Dashboard")

    st.markdown("---")
    st.success("Made by Abi 💚")

# -----------------------------
# Main Title
# -----------------------------
st.image("ecohabit_logo.png", width=150)

st.markdown(
    "<h1 style='text-align:center;'>🌱 EcoHabit AI</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h3 style='text-align:center;'>AI Powered Eco Score Predictor 🌍</h3>",
    unsafe_allow_html=True
)

st.markdown("---")


# -----------------------------
# User Inputs
# -----------------------------
name = st.text_input(
    "👤 Enter Your Name",
    placeholder="Type your name here..."
)

transport = st.selectbox(
    "🚗 Select Your Transport",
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

st.markdown("---")


# -----------------------------
# Predict Button
# -----------------------------
if st.button("🔍 Predict"):

    # Encode Transport
    transport_encoded = encoder.transform([transport])[0]

    # Create Input Data
    input_data = pd.DataFrame({
        "Transport": [transport_encoded],
        "Electricity": [electricity],
        "Plastic": [plastic]
    })

    # Predict Eco Score
    score = int(model.predict(input_data)[0])

    # Keep score between 0 and 100
    score = max(0, min(score, 100))

    # -----------------------------
    # Save Prediction History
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

    # -----------------------------
    # Professional Eco Score
    # -----------------------------
    st.markdown("---")

    st.markdown("## 🌍 Your Eco Score")

    st.markdown(
        f"""
        <div style="text-align:center;">
            <h1 style="font-size:60px;">{score}/100</h1>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.progress(score)

    # -----------------------------
    # AI Tips
    # -----------------------------
    if score >= 90:
        st.success(
            "🌱 Excellent! You are living an eco-friendly lifestyle!"
        )

    elif score >= 70:
        st.info(
            "😊 Good Job! Keep improving your eco habits."
        )

    elif score >= 50:
        st.warning(
            "⚠️ Average Eco Score. Try reducing electricity and plastic usage."
        )

    else:
        st.error(
            "🚨 Your Eco Score is low. Start adopting greener habits today!"
        )


# -----------------------------
# Prediction History
# -----------------------------
st.markdown("---")
st.subheader("📜 Prediction History")


if os.path.exists("user_history.csv"):

    history = pd.read_csv("user_history.csv")

    # Show History
    st.dataframe(
        history,
        use_container_width=True
    )

    # Download History
    st.download_button(
        label="📥 Download History (CSV)",
        data=history.to_csv(index=False).encode("utf-8"),
        file_name="EcoHabitAI_History.csv",
        mime="text/csv"
    )

    st.markdown("---")

    # -----------------------------
    # Statistics Dashboard
    # -----------------------------
    st.subheader("📊 Statistics Dashboard")

    total_predictions = len(history)
    average_score = round(
        history["EcoScore"].mean(), 2
    )
    highest_score = history["EcoScore"].max()
    lowest_score = history["EcoScore"].min()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "👥 Total",
        total_predictions
    )

    col2.metric(
        "📈 Average",
        average_score
    )

    col3.metric(
        "🏆 Highest",
        highest_score
    )

    col4.metric(
        "📉 Lowest",
        lowest_score
    )

    st.markdown("---")

    # -----------------------------
    # Eco Score Trend
    # -----------------------------
    st.subheader("📈 Eco Score Trend")

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(
        history["EcoScore"],
        marker="o",
        linewidth=2
    )

    ax.set_xlabel("Prediction Number")
    ax.set_ylabel("Eco Score")
    ax.set_title("Eco Score Trend")

    st.pyplot(fig)

else:

    st.info("No prediction history available yet.")


# -----------------------------
# Clear Prediction History
# -----------------------------
st.markdown("---")

if st.button("🗑️ Clear Prediction History"):

    if os.path.exists("user_history.csv"):

        os.remove("user_history.csv")

        st.success(
            "Prediction history cleared successfully!"
        )

        st.rerun()

    else:

        st.info(
            "No prediction history found."
        )