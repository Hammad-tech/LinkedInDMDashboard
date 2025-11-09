import streamlit as st
from utils.sheets_api import check_connection
from config import GOOGLE_SHEETS_CREDENTIALS_JSON, SPREADSHEET_ID
import pandas as pd

campaigns_df = st.session_state.get('campaigns_df', pd.DataFrame())
conversations_df = st.session_state.get('conversations_df', pd.DataFrame())
messages_df = st.session_state.get('messages_df', pd.DataFrame())

st.title("⚙️ Settings")

st.markdown("### 🔌 Integrations")

st.markdown("""
    <div style="
        background-color: #1e293b;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    ">
        <h4 style="margin-top: 0; color: #ffffff;">📊 Google Sheets</h4>
""", unsafe_allow_html=True)

connection_status, connection_msg = check_connection()

if connection_status:
    st.success(f"✅ Connected: {connection_msg}")
    st.info(f"📝 Spreadsheet ID: `{SPREADSHEET_ID[:20]}...`")
else:
    st.error(f"❌ Not Connected: {connection_msg}")
    st.warning("Please configure your Google Sheets credentials in the `.env` file")
    
    with st.expander("📖 How to set up Google Sheets integration"):
        st.markdown("""
            1. **Create a Google Cloud Project**
               - Go to [Google Cloud Console](https://console.cloud.google.com/)
               - Create a new project or select an existing one
            
            2. **Enable Google Sheets API**
               - Navigate to APIs & Services > Library
               - Search for "Google Sheets API" and enable it
            
            3. **Create Service Account**
               - Go to APIs & Services > Credentials
               - Click "Create Credentials" > "Service Account"
               - Download the JSON key file
            
            4. **Configure Environment**
               - Copy the entire JSON content
               - Add to `.env` file as `GOOGLE_SHEETS_CREDENTIALS_JSON`
               - Create a Google Sheet and copy its ID from the URL
               - Add as `SPREADSHEET_ID` in `.env`
            
            5. **Share the Sheet**
               - Share your Google Sheet with the service account email
               - Grant "Editor" permissions
        """)

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("""
    <div style="
        background-color: #1e293b;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    ">
        <h4 style="margin-top: 0; color: #ffffff;">🤖 OpenAI API</h4>
""", unsafe_allow_html=True)

st.info("ℹ️ OpenAI integration is used for AI analysis of conversations (intent, sentiment detection)")

if st.button("Test OpenAI Connection"):
    st.warning("OpenAI API configuration coming soon!")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")

st.markdown("### 🎨 AI Configuration")

st.markdown("""
    <div style="
        background-color: #1e293b;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    ">
""", unsafe_allow_html=True)

system_message = st.text_area(
    "Default AI Behavior",
    value="You are a professional sales assistant helping to analyze LinkedIn DM conversations. Your goal is to identify hot leads, understand intent, and suggest appropriate follow-up actions.",
    height=120,
    help="This defines how the AI analyzes conversations"
)

col1, col2 = st.columns(2)

with col1:
    tone_setting = st.selectbox(
        "Response Tone",
        ["Professional", "Friendly", "Casual"],
        index=0
    )

with col2:
    response_length = st.selectbox(
        "Response Length",
        ["Short", "Medium", "Long"],
        index=1
    )

st.markdown("#### Auto-reply Settings")

auto_reply_enabled = st.toggle("Enable Auto-reply", value=False)

if auto_reply_enabled:
    confidence_threshold = st.slider(
        "Minimum Confidence Threshold",
        min_value=0,
        max_value=100,
        value=80,
        help="Only send auto-replies when AI confidence is above this threshold"
    )
    st.info(f"Auto-replies will only be sent when AI confidence is ≥ {confidence_threshold}%")
else:
    st.info("Auto-reply is currently disabled. All responses require manual approval.")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")

st.markdown("### 🔔 Notification Settings")

st.markdown("""
    <div style="
        background-color: #1e293b;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    ">
""", unsafe_allow_html=True)

email_notifications = st.toggle("Email Notifications for Hot Leads", value=True)

if email_notifications:
    notification_email = st.text_input(
        "Notification Email",
        placeholder="your@email.com"
    )

escalation_alerts = st.toggle("Escalation Alerts", value=True)

if escalation_alerts:
    st.info("You'll receive alerts when conversations are marked for human escalation")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")

st.markdown("### 💾 Data Management")

col1, col2 = st.columns(2)

with col1:
    if st.button("🔄 Reset Dummy Data", use_container_width=True):
        st.cache_data.clear()
        st.success("Dummy data cache cleared! Refresh the page to regenerate.")

with col2:
    if st.button("📤 Export All Data", use_container_width=True):
        st.info("Full data export feature coming soon!")

st.markdown("---")

st.markdown("""
    <div style="
        background-color: #1e293b;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
    ">
        <p style="margin: 0; color: #94a3b8;">
            LinkedIn DM Automation Dashboard v1.0
        </p>
        <p style="margin: 0.5rem 0 0 0; color: #64748b; font-size: 0.875rem;">
            Built with Streamlit • Powered by AI
        </p>
    </div>
""", unsafe_allow_html=True)
