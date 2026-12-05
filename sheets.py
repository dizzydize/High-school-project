# sheets.py
# Simple functions to connect to Google Sheets and add a new spin.

from datetime import datetime

import gspread

import config
from roulette_logic import describe_number


def connect_to_sheet():
    """Log in with the service account key and open the first tab of the sheet."""
    client = gspread.service_account(filename=config.CREDENTIALS_FILE)
    spreadsheet = client.open(config.SHEET_NAME)
    return spreadsheet.sheet1


def add_spin(sheet, number):
    """Add one row: Timestamp, Number, Color, Parity, Dozen, Column, Half."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    row = [timestamp] + describe_number(number)

    # Only fill columns A-G, so the dashboard formulas next to the log are not touched
    sheet.append_row(row, value_input_option="USER_ENTERED", table_range="A1:G1")
