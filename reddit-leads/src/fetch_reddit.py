import praw
import time
from datetime import datetime, timedelta
from src.config import REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, REDDIT_USER_AGENT, SUBREDDITS_STRING
from src.keywords import ALL_KEYWORDS

class RedditFetcher:
    def __init__(self):
        if not REDDIT_CLIENT_ID or not REDDIT_CLIENT_SECRET:
            print("Warning: Reddit credentials not found in environment variables.")
            self.reddit = None
        else:
            self.reddit = praw.Reddit(
                client_id=REDDIT_CLIENT_ID,
                client_secret=REDDIT_CLIENT_SECRET,
                user_agent=REDDIT_USER_AGENT
            )

    def fetch_posts(self, limit=50, time_window_minutes=15):
        """
        Fetches posts from the configured subreddits.
        Filters by:
        1. Time window (created within last X minutes)
        2. Keywords (title or body contains at least one keyword)
        """
        if not self.reddit:
            print("Reddit instance not initialized.")
            return []

        print(f"Fetching last {limit} posts from: {SUBREDDITS_STRING}...")
        subreddit = self.reddit.subreddit(SUBREDDITS_STRING)
        
        candidates = []
        cutoff_time = datetime.utcnow() - timedelta(minutes=time_window_minutes)
        
        try:
            for post in subreddit.new(limit=limit):
                post_time = datetime.utcfromtimestamp(post.created_utc)
                
                # Check if post is within time window
                if post_time < cutoff_time:
                    continue

                # content to check
                text_to_check = (post.title + " " + post.selftext).lower()
                
                # Check for keywords
                if any(keyword in text_to_check for keyword in ALL_KEYWORDS):
                    candidates.append({
                        "id": post.id,
                        "title": post.title,
                        "body": post.selftext[:1000], # truncate for LLM/Sheets
                        "url": post.url,
                        "username": str(post.author),
                        "subreddit": str(post.subreddit),
                        "created_utc": post.created_utc,
                        "full_text": f"Title: {post.title}\nBody: {post.selftext}"
                    })
        except Exception as e:
            print(f"Error fetching posts: {e}")

        print(f"Found {len(candidates)} potential leads based on keywords.")
        return candidates

if __name__ == "__main__":
    # Simple test
    fetcher = RedditFetcher()
    posts = fetcher.fetch_posts()
    for p in posts:
        print(f"- {p['title']}")
