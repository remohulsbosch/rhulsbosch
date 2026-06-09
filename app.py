import streamlit as st

st.set_page_config(page_title="Vibe Coding Lab", page_icon="🎨", layout="centered")

BOOKING_BLUE = "#003580"
BOOKING_YELLOW = "#febb02"
BOOKING_WHITE = "#ffffff"

st.markdown(f"""
<style>
    .stApp {{
        background-color: {BOOKING_WHITE};
    }}
    .header-bar {{
        background-color: {BOOKING_BLUE};
        padding: 2rem;
        border-radius: 8px;
        margin-bottom: 2rem;
        text-align: center;
    }}
    .header-bar h1 {{
        color: {BOOKING_WHITE} !important;
        margin: 0 !important;
    }}
    .header-bar p {{
        color: {BOOKING_YELLOW} !important;
        margin: 0.5rem 0 0 0 !important;
        font-size: 1.1rem;
    }}
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="header-bar">
    <h1>Vibe Coding Lab</h1>
    <p>Exploring AI-driven solutions at Booking.com</p>
</div>
""", unsafe_allow_html=True)

st.markdown("### Welcome!")
st.markdown("Use the sidebar to navigate:")
st.markdown("- **Survey** — Share your feedback on today's workshop")
st.markdown("- **Results** — View anonymous aggregated responses")
