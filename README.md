# 💼 LinkedIn DM Automation Dashboard

A professional, production-ready dashboard for managing LinkedIn DM automation campaigns, tracking conversations, and analyzing performance metrics. Built with Streamlit and designed with a modern dark theme inspired by HubSpot CRM.

## 🌟 Features

### 📋 Campaign Management
- Create, edit, and manage multiple outreach campaigns
- Define campaign goals, target audiences, and message templates
- Track campaign performance metrics (sent, replies, conversion rate)
- Support for different follow-up strategies (Aggressive, Moderate, Passive)

### 💬 Conversations Dashboard
- Real-time stats cards showing total conversations, hot leads, active conversations, and response rates
- Advanced filtering by campaign, intent, sentiment, and date range
- Color-coded badges for quick intent identification (hot_lead, interested, question, etc.)
- Search functionality to find specific contacts
- Detailed conversation view with WhatsApp-style chat interface

### 🤖 AI Analysis
- Automatic intent detection (hot_lead, interested, question, unclear, not_interested)
- Sentiment analysis (positive, neutral, negative)
- Confidence scoring for AI predictions
- Suggested actions based on conversation analysis

### 📊 Analytics
- Interactive Plotly charts:
  - Messages sent vs replies over time (line chart)
  - Intent distribution (pie chart)
  - Sentiment breakdown (bar chart)
  - Conversation funnel (funnel chart)
- Key metrics dashboard (response time, conversion rate, AI confidence)
- Campaign performance comparison table
- CSV export functionality for data analysis

### ⚙️ Settings
- Google Sheets integration configuration
- AI behavior customization
- Auto-reply settings with confidence threshold
- Email notification preferences
- Data management tools

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Google Cloud Project with Sheets API enabled (for live data)
- Service account credentials (optional, works with dummy data by default)

### Installation

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment variables (optional for Google Sheets):**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add:
   - `GOOGLE_SHEETS_CREDENTIALS_JSON`: Your Google service account JSON credentials
   - `SPREADSHEET_ID`: Your Google Sheets spreadsheet ID

3. **Run the application:**
   ```bash
   streamlit run app.py --server.port 5000
   ```

4. **Access the dashboard:**
   - Open your browser to `http://localhost:5000`

## 📊 Data Structure

The application uses Google Sheets with the following structure:

### Campaigns Sheet
| Column | Description |
|--------|-------------|
| campaignId | Unique campaign identifier |
| name | Campaign name |
| goal | Campaign objective |
| companyInfo | Company description |
| targetAudience | Target audience description |
| messageTemplate | Initial message template with {name} and {company} variables |
| followupStrategy | Follow-up approach (Aggressive/Moderate/Passive) |
| status | Campaign status (Active/Paused/Completed) |
| createdAt | Creation date |
| totalSent | Total messages sent |
| totalReplies | Total replies received |
| conversionRate | Conversion percentage |

### Conversations Sheet
| Column | Description |
|--------|-------------|
| chatId | Unique conversation identifier |
| campaignId | Associated campaign |
| personName | Contact name |
| personLinkedIn | LinkedIn profile URL |
| lastMessageAt | Timestamp of last message |
| lastMessageFrom | Who sent the last message |
| lastMessageText | Content of last message |
| conversationStatus | Status (active/waiting/archived/completed) |
| intent | AI-detected intent |
| sentiment | AI-detected sentiment |
| urgency | Urgency level (high/medium/low) |
| priority | Priority score (1-5) |
| totalMessages | Total message count |
| ourMessages | Outbound message count |
| theirMessages | Inbound message count |
| aiConfidence | AI confidence score (0-1) |
| needsFollowup | Follow-up flag |

### Messages Sheet
| Column | Description |
|--------|-------------|
| messageId | Unique message identifier |
| chatId | Associated conversation |
| timestamp | Message timestamp |
| direction | inbound or outbound |
| senderName | Sender name |
| messageText | Message content |
| channel | Communication channel (LinkedIn) |

## 🎨 Design Features

- **Modern Dark Theme**: Professional UI with dark background (#0f172a)
- **Color-Coded Intent Badges**:
  - 🔥 Hot Lead (Red #ef4444)
  - 🟠 Interested (Orange #f97316)
  - 🟡 Question (Yellow #eab308)
  - ⚪ Unclear (Gray #94a3b8)
  - ⚫ Not Interested (Dark Gray #64748b)
- **Responsive Design**: Works on desktop and tablet devices
- **Smooth Animations**: Professional transitions and hover effects
- **Professional Typography**: Clean, readable fonts

## 🔧 Google Sheets Setup

1. **Create a Google Cloud Project**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project

2. **Enable Google Sheets API**
   - Navigate to APIs & Services > Library
   - Search for "Google Sheets API" and enable it

3. **Create Service Account**
   - Go to APIs & Services > Credentials
   - Click "Create Credentials" > "Service Account"
   - Download the JSON key file

4. **Configure the Application**
   - Copy the entire JSON content to `.env` as `GOOGLE_SHEETS_CREDENTIALS_JSON`
   - Create a Google Sheet and copy its ID from the URL
   - Add the ID to `.env` as `SPREADSHEET_ID`

5. **Share Your Sheet**
   - Share your Google Sheet with the service account email (found in the JSON)
   - Grant "Editor" permissions

## 📁 Project Structure

```
linkedin-dm-dashboard/
├── app.py                      # Main application entry point
├── config.py                   # Configuration and constants
├── .env.example               # Environment variables template
├── README.md                   # This file
├── requirements.txt            # Python dependencies
├── .streamlit/
│   └── config.toml            # Streamlit configuration
├── components/
│   ├── __init__.py
│   ├── stats_cards.py         # Stats card components
│   └── conversation_modal.py  # Conversation detail modal
├── pages/
│   ├── campaigns.py           # Campaign management page
│   ├── analytics.py           # Analytics dashboard
│   └── settings.py            # Settings page
└── utils/
    ├── __init__.py
    ├── sheets_api.py          # Google Sheets integration
    ├── dummy_data.py          # Dummy data generator
    └── analytics.py           # Analytics calculations and charts
```

## 🎯 Usage

### Using Dummy Data (Default)
The application starts with dummy data by default. This includes:
- 3 sample campaigns
- 50+ realistic conversations
- 200+ messages with realistic timestamps
- Varied intents and sentiments for testing

### Switching to Live Data
1. Configure Google Sheets credentials in `.env`
2. Click "Use Live Data" in the sidebar
3. The app will connect to your Google Sheet

### Creating a Campaign
1. Navigate to "📋 Campaigns" page
2. Click "➕ Add New Campaign"
3. Fill in campaign details
4. Click "💾 Save Campaign"

### Viewing Conversations
1. Go to "🏠 Dashboard"
2. Use filters to narrow down conversations
3. Click "View" on any conversation to see full chat history

### Analyzing Performance
1. Navigate to "📊 Analytics"
2. Select time period and campaign
3. View interactive charts and metrics
4. Export data as CSV for further analysis

## 🚀 Deployment

This application is ready for deployment on Replit or any Streamlit-compatible platform:

1. Ensure all dependencies are installed
2. Configure environment variables
3. Run: `streamlit run app.py --server.port 5000`
4. The app will be available on port 5000

## 🔒 Security Notes

- Never commit `.env` file to version control
- Keep your Google service account credentials secure
- Use environment variables for all sensitive data
- Regularly rotate service account keys

## 📈 Future Enhancements

- Real-time auto-refresh every 30 seconds
- Bulk actions (archive multiple, reassign campaigns)
- Advanced filtering and search
- Email notifications for hot leads
- PDF report generation
- Multi-language support
- Dark/Light theme toggle
- Conversation templates library

## 📝 License

This project is built for demonstration and educational purposes.

## 🙏 Credits

Built with:
- [Streamlit](https://streamlit.io/) - Web framework
- [Plotly](https://plotly.com/) - Interactive charts
- [gspread](https://github.com/burnash/gspread) - Google Sheets API
- [Faker](https://faker.readthedocs.io/) - Dummy data generation
