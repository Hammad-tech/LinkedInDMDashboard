import streamlit as st
import pandas as pd
from utils.analytics import (
    calculate_key_metrics,
    create_messages_over_time_chart,
    create_intent_distribution_chart,
    create_sentiment_breakdown_chart,
    create_funnel_chart,
    create_campaign_performance_table
)
from datetime import datetime, timedelta

campaigns_df = st.session_state.get('campaigns_df', pd.DataFrame())
conversations_df = st.session_state.get('conversations_df', pd.DataFrame())
messages_df = st.session_state.get('messages_df', pd.DataFrame())

st.title("📊 Analytics Dashboard")

col1, col2 = st.columns([2, 2])

with col1:
    time_period = st.selectbox(
        "Time Period",
        ["Last 7 days", "Last 30 days", "Last 90 days", "All time"],
        index=1
    )

with col2:
    if len(campaigns_df) > 0:
        campaign_filter = st.selectbox(
            "Campaign",
            ["All Campaigns"] + list(campaigns_df['name'].unique())
        )
    else:
        campaign_filter = "All Campaigns"

filtered_conversations = conversations_df.copy()
filtered_messages = messages_df.copy()

if campaign_filter != "All Campaigns" and len(campaigns_df) > 0:
    campaign_id = campaigns_df[campaigns_df['name'] == campaign_filter]['campaignId'].iloc[0]
    filtered_conversations = filtered_conversations[filtered_conversations['campaignId'] == campaign_id]
    chat_ids = filtered_conversations['chatId'].tolist()
    filtered_messages = filtered_messages[filtered_messages['chatId'].isin(chat_ids)]

if time_period != "All time" and len(filtered_messages) > 0:
    days_map = {
        "Last 7 days": 7,
        "Last 30 days": 30,
        "Last 90 days": 90
    }
    days = days_map.get(time_period, 30)
    cutoff_date = datetime.now() - timedelta(days=days)
    
    filtered_messages['timestamp'] = pd.to_datetime(filtered_messages['timestamp'])
    filtered_messages = filtered_messages[filtered_messages['timestamp'] >= cutoff_date]
    
    chat_ids = filtered_messages['chatId'].unique().tolist()
    filtered_conversations = filtered_conversations[filtered_conversations['chatId'].isin(chat_ids)]

st.markdown("---")

st.markdown("### 📈 Key Metrics")

metrics = calculate_key_metrics(filtered_conversations, filtered_messages)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Average Response Time", f"{metrics['avg_response_time']}h", delta=None)

with col2:
    st.metric("Conversion Rate", f"{metrics['conversion_rate']}%", delta=None)

with col3:
    st.metric("Response Rate", f"{metrics['response_rate']}%", delta=None)

with col4:
    st.metric("AI Confidence", f"{metrics['avg_confidence']}%", delta=None)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        create_messages_over_time_chart(filtered_messages),
        use_container_width=True,
        config={'displayModeBar': False}
    )

with col2:
    st.plotly_chart(
        create_intent_distribution_chart(filtered_conversations),
        use_container_width=True,
        config={'displayModeBar': False}
    )

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        create_sentiment_breakdown_chart(filtered_conversations),
        use_container_width=True,
        config={'displayModeBar': False}
    )

with col2:
    st.plotly_chart(
        create_funnel_chart(filtered_conversations),
        use_container_width=True,
        config={'displayModeBar': False}
    )

st.markdown("---")

st.markdown("### 🏆 Campaign Performance")

campaign_performance = create_campaign_performance_table(campaigns_df, conversations_df)

if len(campaign_performance) > 0:
    st.dataframe(
        campaign_performance,
        use_container_width=True,
        hide_index=True
    )
    
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        csv = campaign_performance.to_csv(index=False)
        st.download_button(
            label="📥 Export Campaign Data",
            data=csv,
            file_name=f"campaign_performance_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
    
    with col2:
        if len(filtered_conversations) > 0:
            conv_csv = filtered_conversations.to_csv(index=False)
            st.download_button(
                label="📥 Export Conversations",
                data=conv_csv,
                file_name=f"conversations_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
else:
    st.info("No campaign data available")

st.markdown("---")

st.markdown("### 💡 Insights & Recommendations")

if len(filtered_conversations) > 0:
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            <div style="
                background-color: #1e293b;
                border-left: 4px solid #3b82f6;
                padding: 1.5rem;
                border-radius: 12px;
                margin-bottom: 1rem;
            ">
                <h4 style="margin-top: 0; color: #3b82f6;">🎯 Best Performing Intent</h4>
                <p style="color: #cbd5e1;">
                    <strong>{}</strong> leads with the highest engagement rate.
                    Focus on conversations showing this intent for better conversion.
                </p>
            </div>
        """.format(filtered_conversations['intent'].mode()[0] if len(filtered_conversations['intent'].mode()) > 0 else 'N/A'), unsafe_allow_html=True)
    
    with col2:
        positive_sentiment_rate = (len(filtered_conversations[filtered_conversations['sentiment'] == 'positive']) / len(filtered_conversations) * 100) if len(filtered_conversations) > 0 else 0
        
        st.markdown(f"""
            <div style="
                background-color: #1e293b;
                border-left: 4px solid #10b981;
                padding: 1.5rem;
                border-radius: 12px;
                margin-bottom: 1rem;
            ">
                <h4 style="margin-top: 0; color: #10b981;">😊 Sentiment Score</h4>
                <p style="color: #cbd5e1;">
                    <strong>{positive_sentiment_rate:.1f}%</strong> of conversations have positive sentiment.
                    Great job maintaining positive engagement!
                </p>
            </div>
        """, unsafe_allow_html=True)
else:
    st.info("No data available for insights. Start some campaigns to see analytics!")
