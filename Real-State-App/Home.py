import streamlit as st

st.set_page_config(
    page_title="Gurgaon Real Estate Analytics App",
    page_icon="🏠",
)

st.title("Gurgaon Real Estate Intelligence")
st.write(
    "Explore property prices, market trends, and recommendations for Gurgaon."
)

st.subheader("Choose a tool")

price, analysis, recommendations = st.columns(3)

with price:
    st.page_link(
        "pages/1_Price Predictor.py",
        label="Price Predictor",
        icon="💰",
    )

with analysis:
    st.page_link(
        "pages/2_Analysis App.py",
        label="Market Analysis",
        icon="📊",
    )

with recommendations:
    st.page_link(
        "pages/3_Recommend_Appartments.py",
        label="Property Recommendations",
        icon="🏘️",
    )

st.sidebar.info("Choose a tool from the sidebar to get started.")
