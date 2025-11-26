import os
import sys
import time

# Ensure we can import from src regardless of where script is run
# Add the project root (reddit-leads) to sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.fetch_reddit import RedditFetcher
from src.classify_post import PostClassifier
from src.send_to_sheet import SheetUploader

# Determine the project root directory
BASE_DIR = project_root
LOGS_DIR = os.path.join(BASE_DIR, "logs")

# Ensure logs directory exists
os.makedirs(LOGS_DIR, exist_ok=True)

PROCESSED_LOG = os.path.join(LOGS_DIR, "processed_ids.txt")

def load_processed_ids():
    if not os.path.exists(PROCESSED_LOG):
        return set()
    with open(PROCESSED_LOG, "r") as f:
        return set(line.strip() for line in f)

def save_processed_id(post_id):
    with open(PROCESSED_LOG, "a") as f:
        f.write(f"{post_id}\n")

def main():
    print("Starting Reddit Lead Generator...")
    
    # Initialize components
    fetcher = RedditFetcher()
    classifier = PostClassifier()
    uploader = SheetUploader()
    
    # Load history
    processed_ids = load_processed_ids()
    
    # 1. Fetch Posts
    posts = fetcher.fetch_posts(limit=50) # Adjust limit as needed
    
    new_leads_count = 0
    
    for post in posts:
        if post['id'] in processed_ids:
            continue
            
        print(f"Analyzing: {post['title']}...")
        
        # 2. Classify
        # Use full_text for classification
        result = classifier.classify(post['full_text'])
        
        # 3. Process Result
        if result['intent'] == 'yes':
            print(f"--> MATCH FOUND! Confidence: {result['confidence']}%")
            
            payload = {
                "title": post['title'],
                "body": post['body'],
                "url": post['url'],
                "username": post['username'],
                "subreddit": post['subreddit'],
                "intent": result['intent'],
                "confidence": result['confidence'],
                "reason": result['reason']
            }
            
            # 4. Upload
            success = uploader.upload(payload)
            if success:
                new_leads_count += 1
        else:
            print(f"--> Ignored. Reason: {result['reason']}")
            
        # Mark as processed regardless of result to avoid re-checking
        save_processed_id(post['id'])
        processed_ids.add(post['id'])
        
        # Rate limit slightly to be nice to APIs
        time.sleep(1)

    print(f"Done. Processed {len(posts)} posts. Found {new_leads_count} new leads.")

if __name__ == "__main__":
    main()
