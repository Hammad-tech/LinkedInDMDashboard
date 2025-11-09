# Overview

This is a LinkedIn DM Automation Dashboard built with Streamlit that helps users manage LinkedIn outreach campaigns, track conversations, and analyze performance metrics. The application provides a professional, dark-themed interface for viewing conversation analytics, managing campaigns, and monitoring AI-powered intent/sentiment analysis of LinkedIn messages.

The system supports both live data from Google Sheets and dummy data generation for testing purposes.

**Current Status**: MVP Complete ✅
- All core features implemented and tested
- Application running on port 5000
- End-to-end testing passed successfully
- Ready for use with dummy data or Google Sheets integration

**Last Updated**: November 9, 2025

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Framework
**Decision**: Streamlit for the entire UI  
**Rationale**: Streamlit provides rapid development for data-driven dashboards with built-in state management and Python-native components. The app uses a multi-page architecture with separate modules for campaigns, analytics, and settings.

**Key Design Patterns**:
- Page-based routing (pages/ directory)
- Component-based UI (components/ directory)
- Session state for data persistence across page navigation
- Custom CSS injection for dark theme styling

## Data Management
**Decision**: Google Sheets as the primary data source with fallback to generated dummy data  
**Rationale**: Google Sheets provides easy integration for non-technical users while allowing data to be accessed and modified externally. The app gracefully degrades to dummy data when credentials aren't configured.

**Data Structure**:
- Three main data tables: Campaigns, Conversations, Messages
- Conversations track metadata (intent, sentiment, AI confidence, status)
- Messages contain individual chat history with timestamps and direction (inbound/outbound)

## Visualization Layer
**Decision**: Plotly for interactive charts  
**Rationale**: Plotly provides rich, interactive visualizations that work well within Streamlit and support the dashboard's analytics features (line charts, pie charts, funnel charts, bar charts).

## State Management
**Decision**: Streamlit session state for in-memory data caching  
**Rationale**: Session state persists DataFrames across page navigation without requiring database queries, improving performance and user experience.

**Implementation**:
- `st.session_state` stores campaigns_df, conversations_df, messages_df
- Modal dialogs and forms use session state flags (show_campaign_form, edit_campaign_id)

## Styling Approach
**Decision**: Inline CSS with Streamlit markdown and st.markdown()  
**Rationale**: Streamlit's theming is limited, so custom CSS is injected directly into components for precise control over the dark theme aesthetic.

**Color System**:
- Intent-based colors (hot_lead: red, interested: orange, etc.)
- Sentiment colors (positive: green, neutral: blue, negative: red)
- Status colors for conversation states

# External Dependencies

## Google Cloud Platform
- **Google Sheets API**: Primary data source for campaigns, conversations, and messages
- **Authentication**: Service account credentials stored as JSON in environment variables
- **Library**: `gspread` for Python-based Sheets integration
- **Scopes**: spreadsheets and drive access

## Python Libraries
- **streamlit**: Web framework for the dashboard
- **pandas**: Data manipulation and analysis
- **plotly**: Interactive chart generation (graph_objects and express)
- **gspread**: Google Sheets API client
- **google-auth**: OAuth2 service account credentials
- **faker**: Dummy data generation for testing
- **python-dotenv**: Environment variable management

## Configuration
- **Environment Variables**: 
  - `GOOGLE_SHEETS_CREDENTIALS_JSON`: Service account credentials
  - `SPREADSHEET_ID`: Google Sheets document identifier
- **Config File**: Centralized constants for colors, strategies, and statuses

## Data Sources
- **Live Mode**: Google Sheets with three worksheets (Campaigns, Conversations, Messages)
- **Demo Mode**: Faker library generates realistic dummy data when Sheets connection unavailable
- **Export**: CSV export functionality for analytics data