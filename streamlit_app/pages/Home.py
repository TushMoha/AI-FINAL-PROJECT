import streamlit as st

st.set_page_config(
    page_title="AI Water Safety System",
    page_icon="💧",
    layout="wide"
)

st.title("💧 AI Water Safety Prediction System")

st.write("""
Welcome to the **AI-powered water potability analysis platform**, aligned with 
**SDG 6 – Clean Water and Sanitation**.

Use the sidebar to navigate through:
- Home
- Water Safety Prediction
- Learning Resources
- About the Project
""")

st.image("https://images.unsplash.com/photo-1587502536263-6e0f7b7b7818", caption="Clean Water for All")
