import streamlit as st
import json
import os
import secrets
import string

TOKENS_FILE = "tokens.json"

BOOKING_BLUE = "#003580"
BOOKING_LIGHT_BLUE = "#0071c2"
BOOKING_YELLOW = "#febb02"
BOOKING_WHITE = "#ffffff"

st.markdown(f"""
<style>
    .stApp {{
        background-color: {BOOKING_WHITE};
    }}
    h1 {{
        color: {BOOKING_BLUE} !important;
    }}
    h2, h3 {{
        color: {BOOKING_LIGHT_BLUE} !important;
    }}
    .stButton > button {{
        background-color: {BOOKING_LIGHT_BLUE} !important;
        color: white !important;
        border: none !important;
        border-radius: 4px !important;
        padding: 0.5rem 2rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
    }}
    .header-bar {{
        background-color: {BOOKING_BLUE};
        padding: 1.5rem 2rem;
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
    .survey-table {{
        width: 100%;
        border-collapse: collapse;
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 2px 8px rgba(0, 53, 128, 0.1);
        margin: 1rem 0;
    }}
    .survey-table th {{
        background-color: {BOOKING_BLUE};
        color: {BOOKING_WHITE};
        padding: 12px 16px;
        text-align: left;
        font-weight: 600;
    }}
    .survey-table tr:nth-child(even) {{
        background-color: #e8f4fd;
    }}
    .survey-table tr:nth-child(odd) {{
        background-color: {BOOKING_WHITE};
    }}
    .survey-table td {{
        padding: 12px 16px;
        border-bottom: 1px solid #e0e0e0;
        color: #333;
    }}
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="header-bar">
    <h1>Generate Survey Links</h1>
    <p>Admin: create unique one-time survey links for participants</p>
</div>
""", unsafe_allow_html=True)

ADMIN_PASSWORD = st.secrets.get("admin_password", "vibecodelab2026")

password = st.text_input("Enter admin password:", type="password")

if password != ADMIN_PASSWORD:
    if password:
        st.error("Incorrect password.")
    st.stop()


def load_tokens():
    if os.path.exists(TOKENS_FILE):
        with open(TOKENS_FILE, "r") as f:
            return json.load(f)
    return []


def save_tokens(tokens):
    with open(TOKENS_FILE, "w") as f:
        json.dump(tokens, f, indent=2)


def generate_token():
    return "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(12))


st.markdown("---")

num_tokens = st.number_input("How many survey links to generate?", min_value=1, max_value=50, value=10)

base_url = st.text_input(
    "App base URL (from Streamlit Cloud):",
    placeholder="https://your-app.streamlit.app",
)

if st.button("Generate Links"):
    if not base_url:
        st.error("Please enter your app's base URL first.")
    else:
        base_url = base_url.rstrip("/")
        tokens = load_tokens()
        new_links = []

        for _ in range(num_tokens):
            token = generate_token()
            tokens.append({"token": token, "used": False})
            link = f"{base_url}/Survey?token={token}"
            new_links.append(link)

        save_tokens(tokens)

        st.success(f"Generated {num_tokens} unique survey links!")
        st.markdown("### Copy these links (one per participant):")

        links_text = "\n".join(new_links)
        st.code(links_text, language=None)

st.markdown("---")
st.markdown("### Current Token Status")

tokens = load_tokens()
if tokens:
    used = sum(1 for t in tokens if t["used"])
    total = len(tokens)
    st.markdown(f"**{used}** / **{total}** surveys completed")

    html = '<table class="survey-table"><thead><tr><th>#</th><th>Token</th><th>Status</th></tr></thead><tbody>'
    for i, t in enumerate(tokens, 1):
        status = "✅ Submitted" if t["used"] else "⏳ Pending"
        html += f'<tr><td>{i}</td><td><code>{t["token"]}</code></td><td>{status}</td></tr>'
    html += "</tbody></table>"
    st.markdown(html, unsafe_allow_html=True)
else:
    st.info("No tokens generated yet.")
