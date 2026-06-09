import streamlit as st
import json
import os
from datetime import datetime
import secrets
import string


BOOKING_BLUE = "#003580"
BOOKING_LIGHT_BLUE = "#0071c2"
BOOKING_YELLOW = "#febb02"
BOOKING_WHITE = "#ffffff"

TOKENS_FILE = "tokens.json"
RESPONSES_FILE = "responses.json"


def load_json(path):
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return []


def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)


def get_tokens():
    return load_json(TOKENS_FILE)


def mark_token_used(token):
    tokens = get_tokens()
    for t in tokens:
        if t["token"] == token:
            t["used"] = True
    save_json(TOKENS_FILE, tokens)


def is_token_valid(token):
    tokens = get_tokens()
    for t in tokens:
        if t["token"] == token and not t["used"]:
            return True
    return False


# Get token from URL query params
params = st.query_params
token = params.get("token", None)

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
    .stButton > button:hover {{
        background-color: {BOOKING_BLUE} !important;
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
    div[data-testid="stRadio"] label {{
        color: #333 !important;
    }}
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="header-bar">
    <h1>Vibe Coding Lab Survey</h1>
    <p>Help us measure the success of today's workshop!</p>
</div>
""", unsafe_allow_html=True)

# Validate token
if not token:
    st.error("No survey token provided. Please use the unique link you received.")
    st.stop()

if not is_token_valid(token):
    tokens = get_tokens()
    token_exists = any(t["token"] == token for t in tokens)
    if token_exists:
        st.warning("This survey link has already been used. You can only submit once. Thank you!")
    else:
        st.error("Invalid survey link. Please use the unique link you received.")
    st.stop()

# Show survey
st.markdown("### 📋 Workshop Program Overview")

program_data = {
    "Objective": [
        "Tool Familiarization",
        "Governance Awareness",
        "Practical Discovery",
    ],
    "Description": [
        "Get hands-on experience with the AI tools available at Booking.com",
        "Understand the constraints, security guidelines, and booking-specific tooling requirements",
        "Test what AI tools can actually do for our day-to-day work",
    ],
}

html_table = '<table class="survey-table"><thead><tr><th>Objective</th><th>Description</th></tr></thead><tbody>'
for i in range(len(program_data["Objective"])):
    html_table += f'<tr><td>{program_data["Objective"][i]}</td><td>{program_data["Description"][i]}</td></tr>'
html_table += "</tbody></table>"
st.markdown(html_table, unsafe_allow_html=True)

st.markdown("---")
st.markdown("### 🎯 Your Feedback")

SCALE_OPTIONS = ["Not really", "Neutral", "Agree"]

with st.form("survey_form"):
    st.markdown("#### Overall Experience")

    q1 = st.radio(
        "The workshop met my expectations.",
        SCALE_OPTIONS,
        index=None,
        horizontal=True,
    )

    q2 = st.radio(
        "The agenda was well-structured and the pacing was appropriate.",
        SCALE_OPTIONS,
        index=None,
        horizontal=True,
    )

    q3 = st.radio(
        "The workshop was a good use of my time.",
        SCALE_OPTIONS,
        index=None,
        horizontal=True,
    )

    q_fun = st.radio(
        "Activities like this positively impacts my overall engagement/motivation.",
        SCALE_OPTIONS,
        index=None,
        horizontal=True,
    )

    st.markdown("#### Teambuilding & Connection")

    q_team1 = st.radio(
        "This day helped with teambuilding.",
        SCALE_OPTIONS,
        index=None,
        horizontal=True,
    )

    q_team2 = st.radio(
        "I got to know my colleagues better today.",
        SCALE_OPTIONS,
        index=None,
        horizontal=True,
    )

    st.markdown("#### Success Metrics")

    q4 = st.radio(
        "I built a working app that I can show to others.",
        ["Yes", "Partially", "No"],
        index=None,
        horizontal=True,
    )

    q5 = st.radio(
        "I have Claude Code + VS Code set up and ready to use daily.",
        ["Yes", "Partially", "No"],
        index=None,
        horizontal=True,
    )

    q6 = st.radio(
        "I have MCP connections to Booking tools configured.",
        ["Yes", "Partially", "No"],
        index=None,
        horizontal=True,
    )

    q7 = st.radio(
        "My confidence to build my own AI tools has increased.",
        SCALE_OPTIONS,
        index=None,
        horizontal=True,
    )

    st.markdown("#### Tools & Content")

    q8 = st.radio(
        "The AI tools provided were useful and relevant.",
        SCALE_OPTIONS,
        index=None,
        horizontal=True,
    )

    q9 = st.radio(
        "The brainstorm session helped me to be creative.",
        ["Not really", "It was too vague", "Agree"],
        index=None,
        horizontal=True,
    )

    q10 = st.radio(
        "The governance and security guidelines were clear.",
        SCALE_OPTIONS,
        index=None,
        horizontal=True,
    )

    st.markdown("#### Open Feedback")

    q11 = st.text_area(
        "What was the highlight of today's workshop?",
        placeholder="Tell us what worked best...",
    )

    q12 = st.text_area(
        "What would you like to learn more about?",
        placeholder="Topics you'd like to explore further...",
    )

    q13 = st.text_area(
        "What will you use AI tools for going forward?",
        placeholder="Share your future plans...",
    )

    submitted = st.form_submit_button("Submit Survey ✨")

    if submitted:
        required = [q1, q2, q3, q_fun, q_team1, q_team2, q4, q5, q6, q7, q8, q9, q10]
        if not all(required):
            st.error("Please answer all required questions before submitting.")
        else:
            response = {
                "timestamp": datetime.now().isoformat(),
                "expectations_met": q1,
                "well_structured": q2,
                "good_use_of_time": q3,
                "had_fun": q_fun,
                "helped_teambuilding": q_team1,
                "got_to_know_colleagues": q_team2,
                "built_working_app": q4,
                "claude_code_setup": q5,
                "mcp_connections": q6,
                "confidence_increased": q7,
                "tools_useful": q8,
                "brainstorm_helpful": q9,
                "governance_clear": q10,
                "highlight": q11,
                "learn_more": q12,
                "future_use": q13,
            }

            responses = load_json(RESPONSES_FILE)
            responses.append(response)
            save_json(RESPONSES_FILE, responses)

            mark_token_used(token)

            st.success("Thank you for your feedback! Your response has been recorded. 🎉")
            st.balloons()

st.markdown(f"""
<div style="text-align: center; padding: 2rem 0; color: #666; font-size: 0.9rem;">
    Vibe Coding Lab • Booking.com • {datetime.now().strftime('%B %d, %Y')}
</div>
""", unsafe_allow_html=True)
