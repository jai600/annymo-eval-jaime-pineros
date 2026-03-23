from notion_client import Client
import os
from dotenv import load_dotenv

load_dotenv()

notion = Client(auth=os.getenv("NOTION_API_KEY"))

def create_notion_task(name, email, message):
    notion.pages.create(
        parent={"database_id": os.getenv("NOTION_DB_ID")},
        properties={
            "Name": {
                "title": [
                    {"text": {"content": name}}
                ]
            },
            "Email": {
                "rich_text": [
                    {"text": {"content": email}}
                ]
            },
            "Message": {
                "rich_text": [
                    {"text": {"content": message}}
                ]
            }
        }
    )