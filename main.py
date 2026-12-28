import streamlit as st
import pandas as pd
from validator import validate_email

st.set_page_config(
    page_title="MailerCheck - Email Validator",
    page_icon="✉️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Styling ----------
st.markdown("""
<style>
    .stApp { background: #f4f5f7; color: #20242c; }
    section[data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid #e6e8ed;
    }
    .brand {
        font-size: 25px;
        font-weight: 800;
        color: #20242c;
        padding: 10px 0 30px 0;
    }
    .brand span { color: #35bf91; }
    .welcome {
        font-size: 34px;
        font-weight: 750;
        margin: 8px 0 25px 0;
        color: #17191f;
    }
    .panel {
        background: #ffffff;
        border: 1px solid #e6e8ed;
        border-radius: 9px;
        padding: 22px 25px;
        margin-bottom: 20px;
    }
    .panel-title {
        font-size: 21px;
        font-weight: 700;
        color: #20242c;
        margin-bottom: 18px;
    }
    .metric {
        background: #ffffff;
        border: 1px solid #e6e8ed;
        border-radius: 9px;
        padding: 23px;
        min-height: 150px;
    }
    .metric-label { color: #727987; font-size: 14px; }
    .metric-value {
        color: #39bd91;
        font-size: 35px;
        font-weight: 750;
        margin: 8px 0 3px 0;
    }
    div.stButton > button[kind="primary"] {
        background: #5579ee;
        border: 0;
        color: white;
        min-height: 42px;
    }
    div.stButton > button[kind="primary"]:hover {
        background: #4167df;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# ---------- Session data ----------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown(
        '<div class="brand"><span>✔</span> mailercheck</div>',
        unsafe_allow_html=True
    )
    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Email verification",
            "Inbox insights",
            "Usage report",
            "Monitoring",
            "Integrations",
            "API tokens",
            "Account settings",
            "Billing information"
        ],
        label_visibility="collapsed"
    )
    st.divider()
    st.caption("Developed by Mashal Khan")

# ---------- Dashboard ----------
st.markdown('<div class="welcome">Hi, User!</div>', unsafe_allow_html=True)

if page in ["Dashboard", "Email verification"]:
    st.markdown(
        '<div class="panel"><div class="panel-title">'
        'Verify single email address</div>',
        unsafe_allow_html=True
    )

    input_col, button_col = st.columns([5, 1], vertical_alignment="bottom")
    with input_col:
        email = st.text_input(
            "Email address",
            placeholder="email@example.com",
            key="single_email"
        )
    with button_col:
        verify_clicked = st.button(
            "Verify",
            type="primary",
            use_container_width=True
        )

    if verify_clicked:
        is_valid, details = validate_email(email)
        result = {
            "Email": email.strip(),
            "Status": "Valid" if is_valid else "Invalid",
            "Details": details
        }
        st.session_state.history.insert(0, result)
        if is_valid:
            st.success(f"Valid email format: {email.strip()}")
        else:
            st.error(details)

    st.markdown("</div>", unsafe_allow_html=True)

    total = len(st.session_state.history)
    valid_count = sum(row["Status"] == "Valid" for row in st.session_state.history)
    invalid_count = total - valid_count
    valid_rate = round(valid_count / total * 100) if total else 0

    metric1, metric2, metric3 = st.columns(3)
    with metric1:
        st.markdown(
            f'<div class="metric"><div class="metric-label">Total verifications</div>'
            f'<div class="metric-value">{total}</div><div>Emails checked this session</div></div>',
            unsafe_allow_html=True
        )
    with metric2:
        st.markdown(
            f'<div class="metric"><div class="metric-label">Valid emails</div>'
            f'<div class="metric-value">{valid_count}</div><div>Basic format passed</div></div>',
            unsafe_allow_html=True
        )
    with metric3:
        st.markdown(
            f'<div class="metric"><div class="metric-label">Valid format rate</div>'
            f'<div class="metric-value">{valid_rate}%</div>'
            f'<div>{invalid_count} invalid email(s)</div></div>',
            unsafe_allow_html=True
        )

    st.write("")
    st.markdown(
        '<div class="panel"><div class="panel-title">Recent verification</div>',
        unsafe_allow_html=True
    )
    if st.session_state.history:
        history_df = pd.DataFrame(st.session_state.history)
        st.dataframe(history_df, use_container_width=True, hide_index=True)
        csv_data = history_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download verification report (CSV)",
            data=csv_data,
            file_name="email_verification_report.csv",
            mime="text/csv"
        )
    else:
        st.info("No email checks yet. Enter an email address above to get started.")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        '<div class="panel"><div class="panel-title">Integrations</div>'
        '<b>CSV / Excel reporting</b>'
        '<p style="color:#727987">Download your recent verification results as a CSV file.</p>'
        '</div>',
        unsafe_allow_html=True
    )

elif page == "Inbox insights":
    st.subheader("Inbox insights")
    st.info(
        "Inbox insights are not connected in this starter project. "
        "This app currently checks email address format only."
    )

elif page == "Usage report":
    st.subheader("Usage report")
    st.metric("Emails checked this session", len(st.session_state.history))
    if st.session_state.history:
        st.dataframe(
            pd.DataFrame(st.session_state.history),
            use_container_width=True,
            hide_index=True
        )

elif page == "Monitoring":
    st.subheader("Monitoring")
    st.info("No monitoring rules are configured in this beginner version.")

elif page == "Integrations":
    st.subheader("Integrations")
    st.write("CSV report download is available from the Dashboard.")
    st.info("External email provider integrations are not configured.")

elif page == "API tokens":
    st.subheader("API tokens")
    st.info("API token management is not included in this local demo.")

elif page == "Account settings":
    st.subheader("Account settings")
    st.write("MailerCheck demo dashboard")
    st.caption("Created by Mashal Khan")

elif page == "Billing information":
    st.subheader("Billing information")
    st.info("This local beginner project does not use paid services.")

st.caption(
    "Note: This checks basic email syntax only. It does not confirm that "
    "the mailbox exists or can receive email."
)
