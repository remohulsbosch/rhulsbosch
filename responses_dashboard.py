import streamlit as st
import json
import os

st.set_page_config(page_title="Vibe Coding Lab - Results", page_icon="📊", layout="centered")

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
    .pct-high {{
        color: #0a8a3e;
        font-weight: 700;
    }}
    .pct-mid {{
        color: #c77d00;
        font-weight: 700;
    }}
    .pct-low {{
        color: #cc3333;
        font-weight: 700;
    }}
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="header-bar">
    <h1>Vibe Coding Lab Results</h1>
    <p>Anonymous survey responses dashboard</p>
</div>
""", unsafe_allow_html=True)


def load_responses():
    responses_file = "responses.json"
    if os.path.exists(responses_file):
        with open(responses_file, "r") as f:
            return json.load(f)
    return []


def calc_agree_pct(responses, key):
    """Calculate percentage of 'Agree' responses on a 3-point scale."""
    if not responses:
        return 0
    agree_count = sum(1 for r in responses if r.get(key) == "Agree")
    return round((agree_count / len(responses)) * 100)


def calc_brainstorm_pcts(responses):
    """Calculate percentages for the brainstorm question (3 options)."""
    if not responses:
        return 0, 0
    agree = sum(1 for r in responses if r.get("brainstorm_helpful") == "Agree")
    vague = sum(1 for r in responses if r.get("brainstorm_helpful") == "It was too vague")
    return round((agree / len(responses)) * 100), round((vague / len(responses)) * 100)



    """Calculate percentage of 'Yes' responses (Yes=100%, Partially=50%, No=0%)."""
    if not responses:
        return 0
    total = 0
    for r in responses:
        val = r.get(key)
        if val == "Yes":
            total += 100
        elif val == "Partially":
            total += 50
    return round(total / len(responses))


def pct_html(pct):
    """Return colored percentage HTML."""
    if pct >= 70:
        css_class = "pct-high"
    elif pct >= 40:
        css_class = "pct-mid"
    else:
        css_class = "pct-low"
    return f'<span class="{css_class}">{pct}%</span>'


responses = load_responses()

st.markdown(f"### 📊 Responses: **{len(responses)}** submitted")

if not responses:
    st.info("No responses yet. Share the survey and check back later!")
    st.stop()

st.markdown("---")
st.markdown("### 🏆 Success Metrics")

success_metrics = [
    ("A working app built and ready to show others", calc_yes_pct(responses, "built_working_app")),
    ("Claude Code + VS Code set up for daily use", calc_yes_pct(responses, "claude_code_setup")),
    ("MCP connections to Booking tools configured", calc_yes_pct(responses, "mcp_connections")),
    ("Confidence to build own AI tools increased", calc_agree_pct(responses, "confidence_increased")),
]

html = '<table class="survey-table"><thead><tr><th>Success Metric</th><th>Achievement</th></tr></thead><tbody>'
for metric, pct in success_metrics:
    html += f"<tr><td>{metric}</td><td>{pct_html(pct)}</td></tr>"
html += "</tbody></table>"
st.markdown(html, unsafe_allow_html=True)

st.markdown("---")
st.markdown("### 🎯 Overall Experience")

experience_metrics = [
    ("The workshop met expectations", calc_agree_pct(responses, "expectations_met")),
    ("Agenda was well-structured and pacing appropriate", calc_agree_pct(responses, "well_structured")),
    ("Workshop was a good use of time", calc_agree_pct(responses, "good_use_of_time")),
    ("Positively impacts engagement/motivation", calc_agree_pct(responses, "had_fun")),
]

html = '<table class="survey-table"><thead><tr><th>Question</th><th>% Agree</th></tr></thead><tbody>'
for metric, pct in experience_metrics:
    html += f"<tr><td>{metric}</td><td>{pct_html(pct)}</td></tr>"
html += "</tbody></table>"
st.markdown(html, unsafe_allow_html=True)

st.markdown("---")
st.markdown("### 🤝 Teambuilding & Connection")

team_metrics = [
    ("This day helped with teambuilding", calc_agree_pct(responses, "helped_teambuilding")),
    ("Got to know colleagues better", calc_agree_pct(responses, "got_to_know_colleagues")),
]

html = '<table class="survey-table"><thead><tr><th>Question</th><th>% Agree</th></tr></thead><tbody>'
for metric, pct in team_metrics:
    html += f"<tr><td>{metric}</td><td>{pct_html(pct)}</td></tr>"
html += "</tbody></table>"
st.markdown(html, unsafe_allow_html=True)

st.markdown("---")
st.markdown("### 🛠️ Tools & Content")

brainstorm_agree, brainstorm_vague = calc_brainstorm_pcts(responses)

tools_metrics = [
    ("AI tools were useful and relevant", calc_agree_pct(responses, "tools_useful")),
    ("Brainstorm session helped be creative", brainstorm_agree),
    ("Governance and security guidelines were clear", calc_agree_pct(responses, "governance_clear")),
]

html = '<table class="survey-table"><thead><tr><th>Question</th><th>% Agree</th></tr></thead><tbody>'
for metric, pct in tools_metrics:
    html += f"<tr><td>{metric}</td><td>{pct_html(pct)}</td></tr>"
html += f'<tr><td><em>Found brainstorm too vague</em></td><td>{pct_html(100 - brainstorm_vague)} (i.e. {brainstorm_vague}% said too vague)</td></tr>'
html += "</tbody></table>"
st.markdown(html, unsafe_allow_html=True)

st.markdown("---")
st.markdown("### 💬 Open Feedback")
st.markdown("*All responses are anonymous*")

highlights = [r.get("highlight", "").strip() for r in responses if r.get("highlight", "").strip()]
learn_more = [r.get("learn_more", "").strip() for r in responses if r.get("learn_more", "").strip()]
future_use = [r.get("future_use", "").strip() for r in responses if r.get("future_use", "").strip()]

if highlights:
    st.markdown("#### What was the highlight?")
    for h in highlights:
        st.markdown(f"- {h}")

if learn_more:
    st.markdown("#### What would you like to learn more about?")
    for item in learn_more:
        st.markdown(f"- {item}")

if future_use:
    st.markdown("#### What will you use AI tools for?")
    for f in future_use:
        st.markdown(f"- {f}")

st.markdown(f"""
<div style="text-align: center; padding: 2rem 0; color: #666; font-size: 0.9rem;">
    Vibe Coding Lab Results • Booking.com • Anonymous & Aggregated
</div>
""", unsafe_allow_html=True)
