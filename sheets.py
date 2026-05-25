import gspread
import pandas as pd
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from config.settings import CREDENTIALS_FILE, SPREADSHEET_ID, RAW_CSV_FILE, DATA_DIR

def fetch_sheet_as_dataframe():
    SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly", 
            "https://www.googleapis.com/auth/drive.readonly"
            ]


    credentials = Credentials.from_service_account_file(CREDENTIALS_FILE, scopes=SCOPES)
    
    client = gspread.authorize(credentials)
    sheet = client.open_by_key(SPREADSHEET_ID)
    worksheet = sheet.sheet1

    data = worksheet.get_all_records()
    df = pd.DataFrame(data)
    return df

def save_raw_csv(table):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    table.to_csv(RAW_CSV_FILE, index=False, encoding="utf-8-sig")

def fetch_and_save():
    df = fetch_sheet_as_dataframe()
    save_raw_csv(df)
    return df