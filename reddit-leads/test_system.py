import unittest
from unittest.mock import MagicMock, patch
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.getcwd(), "reddit-leads"))

from src.main import main
from src.fetch_reddit import RedditFetcher
from src.classify_post import PostClassifier
from src.send_to_sheet import SheetUploader

class TestRedditLeadSystem(unittest.TestCase):

    @patch('src.main.RedditFetcher')
    @patch('src.main.PostClassifier')
    @patch('src.main.SheetUploader')
    def test_full_flow(self, MockUploader, MockClassifier, MockFetcher):
        print("\n--- Starting System Test ---")

        # 1. Setup Mock Reddit Fetcher
        mock_fetcher_instance = MockFetcher.return_value
        mock_fetcher_instance.fetch_posts.return_value = [
            {
                "id": "test_id_1",
                "title": "I need a developer to build a website",
                "body": "Looking for someone to build a React app.",
                "url": "http://reddit.com/r/test/1",
                "username": "user1",
                "subreddit": "forhire",
                "created_utc": 1234567890,
                "full_text": "Title: I need a developer...\nBody: Looking for..."
            },
            {
                "id": "test_id_2",
                "title": "Just a random discussion",
                "body": "What do you think about AI?",
                "url": "http://reddit.com/r/test/2",
                "username": "user2",
                "subreddit": "technology",
                "created_utc": 1234567890,
                "full_text": "Title: Random...\nBody: AI..."
            }
        ]
        
        # 2. Setup Mock Classifier
        mock_classifier_instance = MockClassifier.return_value
        def side_effect(text):
            if "developer" in text:
                return {"intent": "yes", "confidence": 95, "reason": "Hiring intent detected"}
            return {"intent": "no", "confidence": 10, "reason": "General discussion"}
        mock_classifier_instance.classify.side_effect = side_effect
        
        # 3. Setup Mock Uploader
        mock_uploader_instance = MockUploader.return_value
        mock_uploader_instance.upload.return_value = True

        # 4. Run Main
        # We need to bypass the PROCESSED_LOG or it will skip on second run
        # For test, we can just let it run.
        if os.path.exists(os.path.join("reddit-leads", "logs", "processed_ids.txt")):
            os.remove(os.path.join("reddit-leads", "logs", "processed_ids.txt"))

        # Run the main function
        # We import main inside to patch properly? No, imported at top.
        # But we patched the classes in src.main namespace.
        
        from src.main import main
        main()

        # 5. Assertions
        # Fetcher should be called
        mock_fetcher_instance.fetch_posts.assert_called_once()
        
        # Classifier should be called twice (once for each post)
        self.assertEqual(mock_classifier_instance.classify.call_count, 2)
        
        # Uploader should be called ONLY ONCE (for the first post)
        mock_uploader_instance.upload.assert_called_once()
        
        # Check args of upload
        args, _ = mock_uploader_instance.upload.call_args
        payload = args[0]
        self.assertEqual(payload['title'], "I need a developer to build a website")
        self.assertEqual(payload['intent'], "yes")

        print("--- Test Passed Successfully ---")

if __name__ == '__main__':
    unittest.main()
