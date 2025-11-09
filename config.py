import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_SHEETS_CREDENTIALS_JSON = os.getenv('GOOGLE_SHEETS_CREDENTIALS_JSON', '')
SPREADSHEET_ID = os.getenv('SPREADSHEET_ID', '')

INTENT_COLORS = {
    'hot_lead': '#ef4444',
    'interested': '#f97316',
    'question': '#eab308',
    'unclear': '#94a3b8',
    'not_interested': '#64748b'
}

SENTIMENT_COLORS = {
    'positive': '#10b981',
    'neutral': '#6366f1',
    'negative': '#ef4444'
}

STATUS_COLORS = {
    'active': '#10b981',
    'waiting': '#eab308',
    'archived': '#64748b',
    'completed': '#3b82f6'
}

FOLLOWUP_STRATEGIES = ['Aggressive', 'Moderate', 'Passive']
CAMPAIGN_STATUSES = ['Active', 'Paused', 'Completed']
