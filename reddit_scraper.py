import praw
import os
from dotenv import load_dotenv

load_dotenv()

def get_reddit_client():
    client_id = os.getenv("REDDIT_CLIENT_ID")
    client_secret = os.getenv("REDDIT_CLIENT_SECRET")
    user_agent = os.getenv("REDDIT_USER_AGENT", "python:local_problem_finder:v1.0")
    
    if not client_id or not client_secret:
        raise ValueError("Reddit credentials not found in environment variables.")
        
    reddit = praw.Reddit(
        client_id=client_id,
        client_secret=client_secret,
        user_agent=user_agent
    )
    return reddit

def scrape_subreddit(subreddit_name, city, limit=50):
    reddit = get_reddit_client()
    subreddit = reddit.subreddit(subreddit_name)
    
    posts = []
    # Get hot posts
    for submission in subreddit.hot(limit=limit):
        if not submission.stickied:
            posts.append({
                "source_id": submission.id,
                "title": submission.title,
                "text": submission.selftext,
                "url": submission.url,
                "score": submission.score,
                "source": f"r/{subreddit_name}",
                "city": city
            })
    return posts

def get_reddit_posts(city):
    subreddits = []
    if city.lower() == "karachi":
        subreddits = ["karachi", "pakistan"]
    elif city.lower() == "lahore":
        subreddits = ["lahore", "pakistan"]
    elif city.lower() == "islamabad":
        subreddits = ["islamabad", "pakistan"]
    else:
        subreddits = ["pakistan"]
        
    all_posts = []
    for sub in set(subreddits):
        try:
            posts = scrape_subreddit(sub, city, limit=20)
            all_posts.extend(posts)
        except Exception as e:
            print(f"Error scraping r/{sub}: {e}")
            
    return all_posts
