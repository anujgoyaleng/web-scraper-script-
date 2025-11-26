import requests
import json
import os
from src.config import GOOGLE_SCRIPT_URL

class SheetUploader:
    def __init__(self):
        self.url = GOOGLE_SCRIPT_URL

    def upload(self, data):
        """
        Sends data to Google Sheets via Apps Script Webhook.
        data: dict containing title, body, url, intent, etc.
        """
        if not self.url or "script.google.com" not in self.url:
            print("Google Script URL not configured. logging to file instead.")
            self._log_to_file(data)
            return False

        try:
            response = requests.post(
                self.url,
                data=json.dumps(data),
                headers={'Content-Type': 'application/json'}
            )
            
            if response.status_code == 200:
                print(f"Successfully uploaded: {data.get('title', 'Unknown')}")
                return True
            else:
                print(f"Failed to upload. Status: {response.status_code}, Response: {response.text}")
                return False

        except Exception as e:
            print(f"Error uploading to sheet: {e}")
            return False

    def _log_to_file(self, data):
        # Fallback for local testing
        log_file = os.path.join("logs", "leads_backup.jsonl")
        try:
            with open(log_file, "a", encoding='utf-8') as f:
                f.write(json.dumps(data) + "\n")
            print(f"Saved to local log: {log_file}")
        except Exception as e:
            print(f"Error logging to file: {e}")

if __name__ == "__main__":
    uploader = SheetUploader()
    uploader.upload({
        "title": "Test Post",
        "body": "This is a test.",
        "url": "http://google.com",
        "username": "tester",
        "subreddit": "test",
        "intent": "yes",
        "confidence": 100,
        "reason": "Test run"
    })
