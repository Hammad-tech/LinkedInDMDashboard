import streamlit as st
import pandas as pd
from utils.sheets_api import read_sheet, check_connection
from utils.dummy_data import generate_all_dummy_data
from components.stats_cards import render_stats_row
from components.conversation_modal import render_conversation_detail
from utils.analytics import calculate_key_metrics
from config import INTENT_COLORS, SENTIMENT_COLORS
from datetime import datetime

st.set_page_config(
    page_title="LinkedIn DM Automation Dashboard",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
        .main {
            background-color: #0f172a;
        }
        .stApp {
            background-color: #0f172a;
        }
        div[data-testid="stSidebarContent"] {
            background-color: #1e293b;
        }
        h1, h2, h3, h4, h5, h6, p, label, span {
            color: #ffffff !important;
        }
        .stButton>button {
            background-color: #3b82f6;
            color: white;
            border-radius: 8px;
            border: none;
            padding: 0.5rem 1rem;
            font-weight: 600;
            transition: all 0.3s;
        }
        .stButton>button:hover {
            background-color: #2563eb;
            box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4);
        }
        .stSelectbox, .stMultiSelect, .stTextInput, .stTextArea {
            background-color: #1e293b !important;
        }
        div[data-baseweb="select"] > div {
            background-color: #1e293b;
            border-color: #334155;
        }
        input, textarea {
            background-color: #1e293b !important;
            color: #ffffff !important;
            border-color: #334155 !important;
        }
        .stDataFrame {
            background-color: #1e293b;
        }
        div[data-testid="stMetricValue"] {
            color: #3b82f6!important;
        }
        .css-1d391kg {
            background-color: #1e293b;
        }
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
        }
        .stTabs [data-baseweb="tab"] {
            background-color: #1e293b;
            border-radius: 8px 8px 0 0;
            color: #94a3b8;
            padding: 0.5rem 1rem;
        }
        .stTabs [aria-selected="true"] {
            background-color: #3b82f6;
            color: #ffffff;
        }
    </style>
""", unsafe_allow_html=True)

@st.cache_data(ttl=300)
def load_data(use_dummy=True):
    if use_dummy:
        campaigns, conversations, messages = generate_all_dummy_data()
        return campaigns, conversations, messages
    else:
        campaigns = read_sheet('Campaigns')
        conversations = read_sheet('Conversations')
        messages = read_sheet('Messages')
        return campaigns, conversations, messages

def initialize_session_state():
    if 'use_dummy_data' not in st.session_state:
        st.session_state.use_dummy_data = True
    if 'selected_conversation' not in st.session_state:
        st.session_state.selected_conversation = None
    if 'show_conversation_modal' not in st.session_state:
        st.session_state.show_conversation_modal = False

initialize_session_state()

st.sidebar.markdown("""
    <div style="text-align: center; padding: 1rem 0;">
        <h1 style="color: #3b82f6; margin: 0;">💼 LinkedIn DM</h1>
        <p style="color: #94a3b8; margin: 0.5rem 0 0 0; font-size: 0.9rem;">Automation Dashboard</p>
    </div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    ["🏠 Dashboard", "📋 Campaigns", "📊 Analytics", "⚙️ Settings"],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")

connection_status, connection_msg = check_connection()

if connection_status:
    st.sidebar.success("✅ Google Sheets Connected")
    if st.sidebar.button("Use Live Data"):
        st.session_state.use_dummy_data = False
        st.cache_data.clear()
        st.rerun()
else:
    st.sidebar.warning("⚠️ Google Sheets Not Connected")
    st.sidebar.info("Using dummy data for demonstration")

if not st.session_state.use_dummy_data and st.sidebar.button("Switch to Dummy Data"):
    st.session_state.use_dummy_data = True
    st.cache_data.clear()
    st.rerun()

campaigns_df, conversations_df, messages_df = load_data(st.session_state.use_dummy_data)

st.session_state.campaigns_df = campaigns_df
st.session_state.conversations_df = conversations_df
st.session_state.messages_df = messages_df

if page == "🏠 Dashboard":
    st.title("💬 Conversations Dashboard")
    
    if st.session_state.show_conversation_modal and st.session_state.selected_conversation is not None:
        if st.button("← Back to Dashboard"):
            st.session_state.show_conversation_modal = False
            st.session_state.selected_conversation = None
            st.rerun()
        
        conversation = conversations_df[conversations_df['chatId'] == st.session_state.selected_conversation].iloc[0]
        render_conversation_detail(conversation, messages_df)
    else:
        metrics = calculate_key_metrics(conversations_df, messages_df)
        render_stats_row(metrics)
        
        st.markdown("### 🔍 Filters")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            campaign_filter = st.selectbox(
                "Campaign",
                ["All"] + list(campaigns_df['name'].unique()) if len(campaigns_df) > 0 else ["All"]
            )
        
        with col2:
            intent_filter = st.selectbox(
                "Intent",
                ["All", "hot_lead", "interested", "question", "unclear", "not_interested"]
            )
        
        with col3:
            sentiment_filter = st.selectbox(
                "Sentiment",
                ["All", "positive", "neutral", "negative"]
            )
        
        with col4:
            search_query = st.text_input("🔎 Search by name", "")
        
        filtered_df = conversations_df.copy()
        
        if campaign_filter != "All":
            campaign_id = campaigns_df[campaigns_df['name'] == campaign_filter]['campaignId'].iloc[0]
            filtered_df = filtered_df[filtered_df['campaignId'] == campaign_id]
        
        if intent_filter != "All":
            filtered_df = filtered_df[filtered_df['intent'] == intent_filter]
        
        if sentiment_filter != "All":
            filtered_df = filtered_df[filtered_df['sentiment'] == sentiment_filter]
        
        if search_query:
            filtered_df = filtered_df[filtered_df['personName'].str.contains(search_query, case=False, na=False)]
        
        st.markdown(f"### 📋 Conversations ({len(filtered_df)} total)")
        
        if len(filtered_df) == 0:
            st.info("No conversations found matching your filters.")
        else:
            for idx, conv in filtered_df.iterrows():
                intent_color = INTENT_COLORS.get(conv['intent'], '#94a3b8')
                sentiment_color = SENTIMENT_COLORS.get(conv['sentiment'], '#94a3b8')
                
                col1, col2, col3, col4, col5 = st.columns([2, 2, 1, 1, 1])
                
                with col1:
                    st.markdown(f"""
                        <div style="padding: 0.5rem 0;">
                            <p style="margin: 0; font-weight: 600; color: #ffffff; font-size: 1rem;">
                                {conv['personName']}
                            </p>
                            <p style="margin: 0.25rem 0 0 0; color: #94a3b8; font-size: 0.875rem;">
                                {conv['lastMessageText'][:50]}...
                            </p>
                        </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    st.markdown(f"""
                        <div style="padding: 0.5rem 0;">
                            <p style="margin: 0; color: #cbd5e1; font-size: 0.875rem;">
                                📅 {conv['lastMessageAt']}
                            </p>
                        </div>
                    """, unsafe_allow_html=True)
                
                with col3:
                    st.markdown(f"""
                        <span style="
                            background-color: {intent_color}22;
                            color: {intent_color};
                            padding: 0.25rem 0.75rem;
                            border-radius: 6px;
                            font-size: 0.875rem;
                            font-weight: 600;
                        ">
                            {conv['intent']}
                        </span>
                    """, unsafe_allow_html=True)
                
                with col4:
                    st.markdown(f"""
                        <span style="
                            background-color: {sentiment_color}22;
                            color: {sentiment_color};
                            padding: 0.25rem 0.75rem;
                            border-radius: 6px;
                            font-size: 0.875rem;
                            font-weight: 600;
                        ">
                            {conv['sentiment']}
                        </span>
                    """, unsafe_allow_html=True)
                
                with col5:
                    if st.button("View", key=f"view_{conv['chatId']}"):
                        st.session_state.selected_conversation = conv['chatId']
                        st.session_state.show_conversation_modal = True
                        st.rerun()
                
                st.markdown("---")

elif page == "📋 Campaigns":
    exec(open('pages/campaigns.py').read())

elif page == "📊 Analytics":
    exec(open('pages/analytics.py').read())

elif page == "⚙️ Settings":
    exec(open('pages/settings.py').read())
