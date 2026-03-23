import gspread
from oauth2client.service_account import ServiceAccountCredentials

def save_to_sheets(name, email, message):
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "credentials.json", scope
    )

    client = gspread.authorize(creds)

    sheet = client.open("Contacts").sheet1

    sheet.append_row([name, email, message])