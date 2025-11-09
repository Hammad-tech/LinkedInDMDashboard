import gspread
import pandas as pd
import json
import streamlit as st
from google.oauth2.service_account import Credentials
from config import GOOGLE_SHEETS_CREDENTIALS_JSON, SPREADSHEET_ID

SCOPES = [
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/drive'
]

@st.cache_resource
def get_google_sheets_client():
    try:
        if not GOOGLE_SHEETS_CREDENTIALS_JSON:
            return None
        
        credentials_dict = json.loads(GOOGLE_SHEETS_CREDENTIALS_JSON)
        credentials = Credentials.from_service_account_info(
            credentials_dict,
            scopes=SCOPES
        )
        client = gspread.authorize(credentials)
        return client
    except Exception as e:
        st.error(f"Failed to connect to Google Sheets: {str(e)}")
        return None

def get_spreadsheet():
    client = get_google_sheets_client()
    if client and SPREADSHEET_ID:
        try:
            return client.open_by_key(SPREADSHEET_ID)
        except Exception as e:
            st.error(f"Failed to open spreadsheet: {str(e)}")
            return None
    return None

def read_sheet(sheet_name):
    try:
        spreadsheet = get_spreadsheet()
        if spreadsheet:
            worksheet = spreadsheet.worksheet(sheet_name)
            data = worksheet.get_all_records()
            return pd.DataFrame(data)
        return pd.DataFrame()
    except Exception as e:
        st.error(f"Error reading {sheet_name}: {str(e)}")
        return pd.DataFrame()

def write_sheet(sheet_name, df):
    try:
        spreadsheet = get_spreadsheet()
        if spreadsheet:
            try:
                worksheet = spreadsheet.worksheet(sheet_name)
                worksheet.clear()
            except gspread.exceptions.WorksheetNotFound:
                worksheet = spreadsheet.add_worksheet(title=sheet_name, rows=1000, cols=20)
            
            worksheet.update([df.columns.values.tolist()] + df.values.tolist())
            return True
        return False
    except Exception as e:
        st.error(f"Error writing to {sheet_name}: {str(e)}")
        return False

def append_to_sheet(sheet_name, row_data):
    try:
        spreadsheet = get_spreadsheet()
        if spreadsheet:
            try:
                worksheet = spreadsheet.worksheet(sheet_name)
            except gspread.exceptions.WorksheetNotFound:
                worksheet = spreadsheet.add_worksheet(title=sheet_name, rows=1000, cols=20)
                worksheet.append_row(list(row_data.keys()))
            
            worksheet.append_row(list(row_data.values()))
            return True
        return False
    except Exception as e:
        st.error(f"Error appending to {sheet_name}: {str(e)}")
        return False

def update_row(sheet_name, row_index, row_data):
    try:
        spreadsheet = get_spreadsheet()
        if spreadsheet:
            worksheet = spreadsheet.worksheet(sheet_name)
            cell_list = worksheet.range(row_index, 1, row_index, len(row_data))
            for i, cell in enumerate(cell_list):
                cell.value = row_data[i]
            worksheet.update_cells(cell_list)
            return True
        return False
    except Exception as e:
        st.error(f"Error updating row in {sheet_name}: {str(e)}")
        return False

def delete_row(sheet_name, row_index):
    try:
        spreadsheet = get_spreadsheet()
        if spreadsheet:
            worksheet = spreadsheet.worksheet(sheet_name)
            worksheet.delete_rows(row_index)
            return True
        return False
    except Exception as e:
        st.error(f"Error deleting row from {sheet_name}: {str(e)}")
        return False

def check_connection():
    try:
        client = get_google_sheets_client()
        if client and SPREADSHEET_ID:
            spreadsheet = client.open_by_key(SPREADSHEET_ID)
            return True, "Connected successfully"
        return False, "Missing credentials or spreadsheet ID"
    except Exception as e:
        return False, str(e)
