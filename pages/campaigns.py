import streamlit as st
import pandas as pd
from datetime import datetime
import uuid
from utils.sheets_api import write_sheet
from config import FOLLOWUP_STRATEGIES, CAMPAIGN_STATUSES

campaigns_df = st.session_state.get('campaigns_df', pd.DataFrame())
conversations_df = st.session_state.get('conversations_df', pd.DataFrame())
messages_df = st.session_state.get('messages_df', pd.DataFrame())

st.title("📋 Campaign Management")

if 'show_campaign_form' not in st.session_state:
    st.session_state.show_campaign_form = False
if 'edit_campaign_id' not in st.session_state:
    st.session_state.edit_campaign_id = None

col1, col2 = st.columns([3, 1])

with col1:
    st.markdown("### Active Campaigns")

with col2:
    if st.button("➕ Add New Campaign", use_container_width=True):
        st.session_state.show_campaign_form = True
        st.session_state.edit_campaign_id = None
        st.rerun()

if st.session_state.show_campaign_form:
    st.markdown("---")
    
    if st.session_state.edit_campaign_id:
        st.markdown("### ✏️ Edit Campaign")
        campaign_to_edit = campaigns_df[campaigns_df['campaignId'] == st.session_state.edit_campaign_id].iloc[0]
        default_name = campaign_to_edit['name']
        default_goal = campaign_to_edit['goal']
        default_company = campaign_to_edit['companyInfo']
        default_audience = campaign_to_edit['targetAudience']
        default_template = campaign_to_edit['messageTemplate']
        default_strategy = campaign_to_edit['followupStrategy']
        default_status = campaign_to_edit['status']
    else:
        st.markdown("### ➕ Create New Campaign")
        default_name = ""
        default_goal = ""
        default_company = ""
        default_audience = ""
        default_template = ""
        default_strategy = "Moderate"
        default_status = "Active"
    
    with st.form("campaign_form"):
        campaign_name = st.text_input("Campaign Name *", value=default_name, placeholder="e.g., Fitness Influencer Outreach")
        
        col1, col2 = st.columns(2)
        with col1:
            campaign_goal = st.text_area("Campaign Goal *", value=default_goal, placeholder="e.g., Book discovery calls for fitness influencer agency", height=100)
        with col2:
            company_info = st.text_area("Company Info *", value=default_company, placeholder="e.g., FitLabs - connects brands with fitness influencers", height=100)
        
        target_audience = st.text_input("Target Audience *", value=default_audience, placeholder="e.g., Fitness brand CMOs")
        
        message_template = st.text_area(
            "Initial Message Template *",
            value=default_template,
            placeholder="Hi {name}, noticed {company} is doing great things...",
            height=120,
            help="Use {name} and {company} as placeholders"
        )
        
        col1, col2 = st.columns(2)
        with col1:
            followup_strategy = st.selectbox("Follow-up Strategy", FOLLOWUP_STRATEGIES, index=FOLLOWUP_STRATEGIES.index(default_strategy))
        with col2:
            status = st.selectbox("Status", CAMPAIGN_STATUSES, index=CAMPAIGN_STATUSES.index(default_status))
        
        col1, col2, col3 = st.columns([1, 1, 2])
        with col1:
            submit = st.form_submit_button("💾 Save Campaign", use_container_width=True)
        with col2:
            cancel = st.form_submit_button("❌ Cancel", use_container_width=True)
        
        if submit:
            if campaign_name and campaign_goal and company_info and target_audience and message_template:
                if st.session_state.edit_campaign_id:
                    campaigns_df.loc[campaigns_df['campaignId'] == st.session_state.edit_campaign_id, 'name'] = campaign_name
                    campaigns_df.loc[campaigns_df['campaignId'] == st.session_state.edit_campaign_id, 'goal'] = campaign_goal
                    campaigns_df.loc[campaigns_df['campaignId'] == st.session_state.edit_campaign_id, 'companyInfo'] = company_info
                    campaigns_df.loc[campaigns_df['campaignId'] == st.session_state.edit_campaign_id, 'targetAudience'] = target_audience
                    campaigns_df.loc[campaigns_df['campaignId'] == st.session_state.edit_campaign_id, 'messageTemplate'] = message_template
                    campaigns_df.loc[campaigns_df['campaignId'] == st.session_state.edit_campaign_id, 'followupStrategy'] = followup_strategy
                    campaigns_df.loc[campaigns_df['campaignId'] == st.session_state.edit_campaign_id, 'status'] = status
                    st.session_state.campaigns_df = campaigns_df
                    
                    if not st.session_state.use_dummy_data:
                        write_sheet('Campaigns', campaigns_df)
                    
                    st.success("✅ Campaign updated successfully!")
                else:
                    new_campaign = pd.DataFrame([{
                        'campaignId': str(uuid.uuid4())[:8],
                        'name': campaign_name,
                        'goal': campaign_goal,
                        'companyInfo': company_info,
                        'targetAudience': target_audience,
                        'messageTemplate': message_template,
                        'followupStrategy': followup_strategy,
                        'status': status,
                        'createdAt': datetime.now().strftime('%Y-%m-%d'),
                        'totalSent': 0,
                        'totalReplies': 0,
                        'conversionRate': 0
                    }])
                    
                    campaigns_df = pd.concat([campaigns_df, new_campaign], ignore_index=True)
                    st.session_state.campaigns_df = campaigns_df
                    
                    if not st.session_state.use_dummy_data:
                        write_sheet('Campaigns', campaigns_df)
                    
                    st.success("✅ Campaign created successfully!")
                
                st.session_state.show_campaign_form = False
                st.session_state.edit_campaign_id = None
                st.cache_data.clear()
                st.rerun()
            else:
                st.error("Please fill in all required fields marked with *")
        
        if cancel:
            st.session_state.show_campaign_form = False
            st.session_state.edit_campaign_id = None
            st.rerun()

st.markdown("---")

if len(campaigns_df) == 0:
    st.info("📭 No campaigns yet. Click 'Add New Campaign' to get started!")
else:
    for idx, campaign in campaigns_df.iterrows():
        status_color = {
            'Active': '#10b981',
            'Paused': '#eab308',
            'Completed': '#64748b'
        }.get(campaign['status'], '#94a3b8')
        
        with st.container():
            st.markdown(f"""
                <div style="
                    background-color: #1e293b;
                    border-left: 4px solid {status_color};
                    padding: 1.5rem;
                    border-radius: 12px;
                    margin-bottom: 1rem;
                    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
                ">
                    <div style="display: flex; justify-content: space-between; align-items: start;">
                        <div style="flex: 1;">
                            <h3 style="margin: 0 0 0.5rem 0; color: #ffffff;">{campaign['name']}</h3>
                            <p style="margin: 0.5rem 0; color: #cbd5e1; font-size: 0.95rem;">
                                <strong>Goal:</strong> {campaign['goal']}
                            </p>
                            <p style="margin: 0.5rem 0; color: #cbd5e1; font-size: 0.9rem;">
                                <strong>Target:</strong> {campaign['targetAudience']} | 
                                <strong>Strategy:</strong> {campaign['followupStrategy']} | 
                                <strong>Created:</strong> {campaign['createdAt']}
                            </p>
                        </div>
                        <div>
                            <span style="
                                background-color: {status_color}22;
                                color: {status_color};
                                padding: 0.5rem 1rem;
                                border-radius: 8px;
                                font-weight: 600;
                            ">
                                {campaign['status']}
                            </span>
                        </div>
                    </div>
                    <div style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid #334155;">
                        <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem;">
                            <div>
                                <p style="margin: 0; color: #94a3b8; font-size: 0.875rem;">Sent</p>
                                <p style="margin: 0.25rem 0 0 0; color: #3b82f6; font-size: 1.5rem; font-weight: 700;">
                                    {campaign['totalSent']}
                                </p>
                            </div>
                            <div>
                                <p style="margin: 0; color: #94a3b8; font-size: 0.875rem;">Replies</p>
                                <p style="margin: 0.25rem 0 0 0; color: #10b981; font-size: 1.5rem; font-weight: 700;">
                                    {campaign['totalReplies']}
                                </p>
                            </div>
                            <div>
                                <p style="margin: 0; color: #94a3b8; font-size: 0.875rem;">Conversion Rate</p>
                                <p style="margin: 0.25rem 0 0 0; color: #eab308; font-size: 1.5rem; font-weight: 700;">
                                    {campaign['conversionRate']}%
                                </p>
                            </div>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            col1, col2, col3, col4 = st.columns([1, 1, 1, 3])
            with col1:
                if st.button("✏️ Edit", key=f"edit_{campaign['campaignId']}"):
                    st.session_state.edit_campaign_id = campaign['campaignId']
                    st.session_state.show_campaign_form = True
                    st.rerun()
            with col2:
                if st.button("📋 Duplicate", key=f"dup_{campaign['campaignId']}"):
                    st.info("Duplicate feature coming soon!")
            with col3:
                if st.button("🗑️ Delete", key=f"del_{campaign['campaignId']}"):
                    st.warning("Delete feature requires confirmation")
            
            st.markdown("<br>", unsafe_allow_html=True)
