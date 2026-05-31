"""
google_maps_scraper.py — Scrape Google Maps reviews for local businesses.
Uses the free Google Places Text Search API (limited to 1000 free requests/month).

Requires GOOGLE_MAPS_API_KEY in your .env file.
Get one free at: https://console.cloud.google.com/apis/credentials
"""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

PLACES_TEXT_SEARCH = "https://maps.googleapis.com/maps/api/place/textsearch/json"
PLACE_DETAILS = "https://maps.googleapis.com/maps/api/place/details/json"


def get_api_key():
    key = os.getenv("GOOGLE_MAPS_API_KEY")
    if not key:
        return None
    return key


def search_places(query, city, api_key):
    """Search for places matching a query in a city."""
    params = {
        "query": f"{query} in {city}, Pakistan",
        "key": api_key,
    }
    resp = requests.get(PLACES_TEXT_SEARCH, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json().get("results", [])[:5]  # Top 5 results


def get_reviews(place_id, api_key):
    """Get reviews for a specific place."""
    params = {
        "place_id": place_id,
        "fields": "name,rating,reviews",
        "key": api_key,
    }
    resp = requests.get(PLACE_DETAILS, params=params, timeout=10)
    resp.raise_for_status()
    result = resp.json().get("result", {})
    return result.get("reviews", []), result.get("name", ""), result.get("rating", 0)


def scrape_google_maps_reviews(city):
    """
    Scrape low-rated reviews from Google Maps for key business categories.
    Returns posts formatted for the classifier pipeline.
    """
    api_key = get_api_key()
    if not api_key:
        print("  ⚠ Google Maps API key not set. Skipping Google Maps source.")
        return []

    # Search for businesses in our target categories with poor service
    search_queries = [
        "hospitals",
        "home repair services",
        "restaurants",
        "delivery services",
        "public transport bus station",
    ]

    all_posts = []
    for query in search_queries:
        try:
            places = search_places(query, city, api_key)
            for place in places:
                place_id = place.get("place_id")
                if not place_id:
                    continue

                reviews, name, rating = get_reviews(place_id, api_key)

                # Only look at negative reviews (1-3 stars) — these contain real problems
                negative_reviews = [r for r in reviews if r.get("rating", 5) <= 3]

                for review in negative_reviews:
                    text = review.get("text", "")
                    if len(text) < 30:
                        continue  # Skip very short reviews

                    all_posts.append({
                        "source_id": f"gmaps_{place_id}_{review.get('time', '')}",
                        "title": f"[{rating}★ {name}] — Google Maps Review ({city})",
                        "text": text,
                        "url": f"https://www.google.com/maps/place/?q=place_id:{place_id}",
                        "score": 0,
                        "source": "Google Maps",
                        "city": city,
                    })

            print(f"  ✓ Google Maps '{query}': {len(all_posts)} negative reviews")
        except Exception as e:
            print(f"  ✗ Google Maps '{query}': {e}")

    return all_posts
