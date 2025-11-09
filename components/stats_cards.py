import streamlit as st

def render_stat_card(title, value, subtitle="", color="#3b82f6", icon="📊"):
    st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, {color}22 0%, {color}11 100%);
            border-left: 4px solid {color};
            padding: 1.5rem;
            border-radius: 12px;
            margin-bottom: 1rem;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        ">
            <div style="display: flex; align-items: center; gap: 1rem;">
                <div style="font-size: 2rem;">{icon}</div>
                <div style="flex: 1;">
                    <p style="margin: 0; color: #94a3b8; font-size: 0.875rem; font-weight: 500;">
                        {title}
                    </p>
                    <p style="margin: 0.25rem 0 0 0; color: #ffffff; font-size: 2rem; font-weight: 700;">
                        {value}
                    </p>
                    {f'<p style="margin: 0.25rem 0 0 0; color: #cbd5e1; font-size: 0.875rem;">{subtitle}</p>' if subtitle else ''}
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_stats_row(stats):
    cols = st.columns(4)
    
    with cols[0]:
        render_stat_card(
            "Total Conversations",
            stats.get('total_conversations', 0),
            "All time",
            "#3b82f6",
            "💬"
        )
    
    with cols[1]:
        render_stat_card(
            "Hot Leads",
            stats.get('hot_leads', 0),
            f"{stats.get('conversion_rate', 0)}% conversion",
            "#ef4444",
            "🔥"
        )
    
    with cols[2]:
        render_stat_card(
            "Active Conversations",
            stats.get('active_conversations', 0),
            "Ongoing",
            "#10b981",
            "✅"
        )
    
    with cols[3]:
        render_stat_card(
            "Response Rate",
            f"{stats.get('response_rate', 0)}%",
            f"Avg: {stats.get('avg_response_time', 0)}h",
            "#eab308",
            "⚡"
        )
