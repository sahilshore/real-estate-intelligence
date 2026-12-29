import streamlit as st

st.set_page_config(
    page_title="Gurgaon Real Estate Analytics App",
    page_icon="🏠",
)

st.title("Gurgaon Real Estate Intelligence")
st.write(
    "Explore property prices, market trends, and recommendations for Gurgaon."
)

st.subheader("Available tools")

price, analysis, recommendations = st.columns(3)

with price:
    st.markdown("### 💰 Price Predictor")
    st.write("Estimate a property's price from its features.")

with analysis:
    st.markdown("### 📊 Market Analysis")
    st.write("Explore Gurgaon property prices and market trends.")

with recommendations:
    st.markdown("### 🏘️ Property Recommendations")
    st.write("Find nearby and similar properties.")

st.sidebar.info("Choose a tool from the sidebar to get started.")
