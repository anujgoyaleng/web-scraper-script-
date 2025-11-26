import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Reddit API Credentials
REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT")

# Google Apps Script URL
GOOGLE_SCRIPT_URL = os.getenv("GOOGLE_SCRIPT_URL")

# LLM Configuration
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "http://localhost:11434/v1")
LLM_MODEL = os.getenv("LLM_MODEL", "llama3")

# Subreddits to monitor
SUBREDDITS = [
    "Entrepreneur",
    "startups",
    "webdev",
    "freelance",
    "softwaredevelopment",
    "programming",
    "indiehackers",
    "saas",
    "saasgrowth",
    "hiring",
    "forhire",
    "buildapcforme",
    "buildmeapc",
    "fullstack"
]

# Combined string for PRAW (e.g., "sub1+sub2+sub3")
SUBREDDITS_STRING = "+".join(SUBREDDITS)
