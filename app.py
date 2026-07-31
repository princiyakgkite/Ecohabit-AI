import streamlit as st

st.set_page_config(
    page_title="EcoHabit AI",
    page_icon="🌱"
)

st.title("🌱 EcoHabit AI")
st.write("Hello Abi! My first Streamlit app is working.")
st.markdown("---")

name = st.text_input("👤 Enter your Name")

transport = st.selectbox(
    "🚗 Select your Transport",
    ["Walking", "Bicycle", "Bus", "Train", "Car"]
)

electricity = st.slider(
    "⚡ Daily Electricity Usage (Hours)",
    0, 24, 5
)

plastic = st.slider(
    "🛍️ Plastic Items Used Per Day",
    0, 10, 2
)

if st.button("🔍 Predict"):

    score = 100

    if transport == "Car":
        score -= 30
    elif transport == "Bus":
        score -= 10
    elif transport == "Train":
        score -= 5
    elif transport == "Bicycle":
        score += 10
    elif transport == "Walking":
        score += 15

    score -= electricity * 2
    score -= plastic * 3

    score = max(0, min(100, score))

    st.success(f"Hello {name}!")

    st.subheader(f"🌍 Your Eco Score: {score}/100")

    if score >= 80:
        st.balloons()
        st.success("Excellent! You are living an eco-friendly lifestyle. 🌱")

    elif score >= 50:
        st.warning("Good! But you can still reduce your carbon footprint. ♻️")

    else:
        st.error("Your environmental impact is high. Let's improve together! 🌍")
    has been received.")