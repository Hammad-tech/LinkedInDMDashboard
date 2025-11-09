import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta

def calculate_key_metrics(conversations_df, messages_df):
    metrics = {}
    
    total_conversations = len(conversations_df)
    hot_leads = len(conversations_df[conversations_df['intent'] == 'hot_lead'])
    
    metrics['total_conversations'] = total_conversations
    metrics['hot_leads'] = hot_leads
    metrics['active_conversations'] = len(conversations_df[conversations_df['conversationStatus'].isin(['active', 'waiting'])])
    metrics['response_rate'] = round((conversations_df['theirMessages'].sum() / conversations_df['ourMessages'].sum() * 100), 1) if conversations_df['ourMessages'].sum() > 0 else 0
    metrics['conversion_rate'] = round((hot_leads / total_conversations * 100), 1) if total_conversations > 0 else 0
    metrics['avg_confidence'] = round(conversations_df['aiConfidence'].mean() * 100, 1) if len(conversations_df) > 0 else 0
    
    if len(messages_df) > 0:
        messages_df['timestamp'] = pd.to_datetime(messages_df['timestamp'])
        response_times = []
        for chat_id in messages_df['chatId'].unique():
            chat_messages = messages_df[messages_df['chatId'] == chat_id].sort_values('timestamp')
            for i in range(1, len(chat_messages)):
                if chat_messages.iloc[i]['direction'] == 'outbound' and chat_messages.iloc[i-1]['direction'] == 'inbound':
                    time_diff = (chat_messages.iloc[i]['timestamp'] - chat_messages.iloc[i-1]['timestamp']).total_seconds() / 3600
                    response_times.append(time_diff)
        
        metrics['avg_response_time'] = round(sum(response_times) / len(response_times), 1) if response_times else 0
    else:
        metrics['avg_response_time'] = 0
    
    return metrics

def create_messages_over_time_chart(messages_df):
    if len(messages_df) == 0:
        return go.Figure()
    
    messages_df['timestamp'] = pd.to_datetime(messages_df['timestamp'])
    messages_df['date'] = messages_df['timestamp'].dt.date
    
    daily_stats = messages_df.groupby(['date', 'direction']).size().unstack(fill_value=0).reset_index()
    
    fig = go.Figure()
    
    if 'outbound' in daily_stats.columns:
        fig.add_trace(go.Scatter(
            x=daily_stats['date'],
            y=daily_stats['outbound'],
            name='Messages Sent',
            line=dict(color='#3b82f6', width=3),
            fill='tonexty'
        ))
    
    if 'inbound' in daily_stats.columns:
        fig.add_trace(go.Scatter(
            x=daily_stats['date'],
            y=daily_stats['inbound'],
            name='Replies Received',
            line=dict(color='#10b981', width=3),
            fill='tozeroy'
        ))
    
    fig.update_layout(
        title='Messages Sent vs Replies Over Time',
        xaxis_title='Date',
        yaxis_title='Count',
        hovermode='x unified',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#ffffff'),
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )
    
    return fig

def create_intent_distribution_chart(conversations_df):
    if len(conversations_df) == 0:
        return go.Figure()
    
    intent_counts = conversations_df['intent'].value_counts()
    
    colors = ['#ef4444', '#f97316', '#eab308', '#94a3b8', '#64748b']
    
    fig = go.Figure(data=[go.Pie(
        labels=intent_counts.index,
        values=intent_counts.values,
        hole=0.4,
        marker=dict(colors=colors[:len(intent_counts)]),
        textinfo='label+percent',
        textfont=dict(color='#ffffff')
    )])
    
    fig.update_layout(
        title='Intent Distribution',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#ffffff'),
        showlegend=True
    )
    
    return fig

def create_sentiment_breakdown_chart(conversations_df):
    if len(conversations_df) == 0:
        return go.Figure()
    
    sentiment_counts = conversations_df['sentiment'].value_counts()
    
    colors = {'positive': '#10b981', 'neutral': '#6366f1', 'negative': '#ef4444'}
    bar_colors = [colors.get(sent, '#94a3b8') for sent in sentiment_counts.index]
    
    fig = go.Figure(data=[go.Bar(
        x=sentiment_counts.index,
        y=sentiment_counts.values,
        marker=dict(color=bar_colors),
        text=sentiment_counts.values,
        textposition='auto',
    )])
    
    fig.update_layout(
        title='Sentiment Breakdown',
        xaxis_title='Sentiment',
        yaxis_title='Count',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#ffffff')
    )
    
    return fig

def create_funnel_chart(conversations_df):
    if len(conversations_df) == 0:
        return go.Figure()
    
    stages = {
        'New Conversations': len(conversations_df),
        'Active Engagement': len(conversations_df[conversations_df['conversationStatus'].isin(['active', 'waiting'])]),
        'Interested': len(conversations_df[conversations_df['intent'].isin(['hot_lead', 'interested'])]),
        'Hot Leads': len(conversations_df[conversations_df['intent'] == 'hot_lead']),
        'Converted': len(conversations_df[conversations_df['conversationStatus'] == 'completed'])
    }
    
    fig = go.Figure(go.Funnel(
        y=list(stages.keys()),
        x=list(stages.values()),
        textinfo="value+percent initial",
        marker=dict(color=['#3b82f6', '#10b981', '#eab308', '#ef4444', '#10b981'])
    ))
    
    fig.update_layout(
        title='Conversation Funnel',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#ffffff')
    )
    
    return fig

def create_campaign_performance_table(campaigns_df, conversations_df):
    if len(campaigns_df) == 0:
        return pd.DataFrame()
    
    campaign_stats = []
    for _, campaign in campaigns_df.iterrows():
        campaign_convos = conversations_df[conversations_df['campaignId'] == campaign['campaignId']]
        
        stats = {
            'Campaign': campaign['name'],
            'Sent': campaign['totalSent'],
            'Replies': len(campaign_convos),
            'Conversion Rate': f"{campaign['conversionRate']}%",
            'Hot Leads': len(campaign_convos[campaign_convos['intent'] == 'hot_lead']),
            'Status': campaign['status']
        }
        campaign_stats.append(stats)
    
    return pd.DataFrame(campaign_stats)
