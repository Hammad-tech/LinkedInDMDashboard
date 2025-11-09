import streamlit as st
import pandas as pd
from datetime import datetime

def render_message_bubble(message, is_outbound=False):
    bg_color = "#3b82f6" if is_outbound else "#334155"
    align = "flex-end" if is_outbound else "flex-start"
    
    timestamp = message.get('timestamp', '')
    if isinstance(timestamp, str):
        try:
            timestamp_obj = datetime.strptime(timestamp, '%Y-%m-%d %H:%M:%S')
            timestamp_str = timestamp_obj.strftime('%b %d, %I:%M %p')
        except:
            timestamp_str = timestamp
    else:
        timestamp_str = str(timestamp)
    
    st.markdown(f"""
        <div style="display: flex; justify-content: {align}; margin-bottom: 1rem;">
            <div style="
                background-color: {bg_color};
                padding: 0.75rem 1rem;
                border-radius: 12px;
                max-width: 70%;
                box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
            ">
                <p style="margin: 0; color: #ffffff; font-size: 0.95rem; line-height: 1.5;">
                    {message.get('messageText', '')}
                </p>
                <p style="margin: 0.5rem 0 0 0; color: #cbd5e1; font-size: 0.75rem;">
                    {timestamp_str}
                </p>
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_conversation_detail(conversation, messages_df):
    st.markdown(f"""
        <h2 style="color: #ffffff; margin-bottom: 1.5rem;">
            💬 Conversation with {conversation['personName']}
        </h2>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
            <div style="
                background-color: #1e293b;
                border-radius: 12px;
                padding: 1.5rem;
                margin-bottom: 1rem;
                max-height: 600px;
                overflow-y: auto;
            ">
        """, unsafe_allow_html=True)
        
        chat_messages = messages_df[messages_df['chatId'] == conversation['chatId']].sort_values('timestamp')
        
        if len(chat_messages) == 0:
            st.info("No messages in this conversation yet.")
        else:
            for _, message in chat_messages.iterrows():
                render_message_bubble(message, message['direction'] == 'outbound')
                
                if message['direction'] == 'inbound':
                    st.markdown(f"""
                        <div style="display: flex; justify-content: flex-start; margin-bottom: 1rem;">
                            <div style="
                                background-color: #0f172a;
                                padding: 0.5rem 0.75rem;
                                border-radius: 8px;
                                font-size: 0.75rem;
                                color: #cbd5e1;
                            ">
                                Intent: <span style="color: #3b82f6;">{conversation['intent']}</span> | 
                                Sentiment: <span style="color: #10b981;">{conversation['sentiment']}</span> | 
                                Confidence: <span style="color: #eab308;">{int(conversation['aiConfidence'] * 100)}%</span>
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div style="
                background-color: #1e293b;
                border-radius: 12px;
                padding: 1.5rem;
                margin-bottom: 1rem;
            ">
                <h3 style="color: #ffffff; margin-top: 0;">👤 Person Info</h3>
                <p style="color: #cbd5e1; margin: 0.5rem 0;">
                    <strong>Name:</strong> {conversation['personName']}
                </p>
                <p style="color: #cbd5e1; margin: 0.5rem 0;">
                    <strong>LinkedIn:</strong> <a href="{conversation['personLinkedIn']}" target="_blank" style="color: #3b82f6;">Profile</a>
                </p>
                <p style="color: #cbd5e1; margin: 0.5rem 0;">
                    <strong>Status:</strong> {conversation['conversationStatus']}
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
            <div style="
                background-color: #1e293b;
                border-radius: 12px;
                padding: 1.5rem;
                margin-bottom: 1rem;
            ">
                <h3 style="color: #ffffff; margin-top: 0;">🤖 AI Analysis</h3>
                <p style="color: #cbd5e1; margin: 0.5rem 0;">
                    <strong>Intent:</strong> <span style="color: #3b82f6;">{conversation['intent']}</span>
                </p>
                <p style="color: #cbd5e1; margin: 0.5rem 0;">
                    <strong>Sentiment:</strong> <span style="color: #10b981;">{conversation['sentiment']}</span>
                </p>
                <p style="color: #cbd5e1; margin: 0.5rem 0;">
                    <strong>Urgency:</strong> <span style="color: #eab308;">{conversation['urgency']}</span>
                </p>
                <p style="color: #cbd5e1; margin: 0.5rem 0;">
                    <strong>Confidence:</strong> {int(conversation['aiConfidence'] * 100)}%
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div style="
                background-color: #1e293b;
                border-radius: 12px;
                padding: 1.5rem;
            ">
                <h3 style="color: #ffffff; margin-top: 0;">📊 Stats</h3>
        """, unsafe_allow_html=True)
        st.markdown(f"""
                <p style="color: #cbd5e1; margin: 0.5rem 0;">
                    <strong>Total Messages:</strong> {conversation['totalMessages']}
                </p>
                <p style="color: #cbd5e1; margin: 0.5rem 0;">
                    <strong>Our Messages:</strong> {conversation['ourMessages']}
                </p>
                <p style="color: #cbd5e1; margin: 0.5rem 0;">
                    <strong>Their Messages:</strong> {conversation['theirMessages']}
                </p>
            </div>
        """, unsafe_allow_html=True)
