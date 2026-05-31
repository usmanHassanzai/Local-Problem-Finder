"""
main.py — The core pipeline that scrapes sources, classifies problems, 
generates startup ideas, and saves everything to the database.

Sources: Reddit, Google Maps Reviews, 7+ Pakistani News RSS Feeds
AI Engine: HuggingFace (Llama-3.2-3B-Instruct) via LangChain
"""
import pandas as pd
from reddit_scraper import get_reddit_posts
from rss_scraper import get_news_feeds
from google_maps_scraper import scrape_google_maps_reviews
from classifier import get_classifier_chain, classify_post
from database import SessionLocal, save_opportunity
import time
import os
from dotenv import load_dotenv

load_dotenv()


def main():
    print("=" * 60)
    print("🔎 LOCAL PROBLEM FINDER AGENT")
    print("   Finding real problems & startup ideas from Pakistan")
    print("=" * 60)

    cities = ["Karachi", "Lahore", "Islamabad"]
    all_posts = []

    # ────────────────────────────────────────────────
    # STEP 1: Gather data from ALL sources
    # ────────────────────────────────────────────────
    for city in cities:
        print(f"\n{'─'*40}")
        print(f"📍 Gathering data for {city}")
        print(f"{'─'*40}")

        # Source 1: Reddit (requires API keys — graceful skip if not set)
        reddit_key = os.getenv("REDDIT_CLIENT_ID")
        if reddit_key:
            print(f"\n📌 Reddit:")
            try:
                reddit_posts = get_reddit_posts(city)
                all_posts.extend(reddit_posts)
                print(f"  ✓ Found {len(reddit_posts)} Reddit posts")
            except Exception as e:
                print(f"  ✗ Reddit error: {e}")
        else:
            print(f"\n📌 Reddit: ⚠ Skipped (no API key in .env)")

        # Source 2: RSS News Feeds (FREE — no keys needed)
        print(f"\n📰 News RSS Feeds:")
        try:
            rss_posts = get_news_feeds(city)
            all_posts.extend(rss_posts)
        except Exception as e:
            print(f"  ✗ RSS error: {e}")

        # Source 3: Google Maps Reviews (requires API key — graceful skip)
        gmaps_key = os.getenv("GOOGLE_MAPS_API_KEY")
        if gmaps_key:
            print(f"\n🗺️  Google Maps Reviews:")
            try:
                gmaps_posts = scrape_google_maps_reviews(city)
                all_posts.extend(gmaps_posts)
            except Exception as e:
                print(f"  ✗ Google Maps error: {e}")
        else:
            print(f"\n🗺️  Google Maps: ⚠ Skipped (no API key in .env)")

    print(f"\n{'='*60}")
    print(f"📊 Total items to process: {len(all_posts)}")
    print(f"{'='*60}")

    if not all_posts:
        print("❌ No items found from any source. Check your .env file.")
        return

    # ────────────────────────────────────────────────
    # STEP 2: Initialize AI classifier
    # ────────────────────────────────────────────────
    print("\n🤖 Initializing AI classifier (HuggingFace)...")
    try:
        chain = get_classifier_chain()
        print("  ✓ AI model ready")
    except Exception as e:
        print(f"  ✗ Failed to initialize HuggingFace model: {e}")
        print("  Make sure HUGGINGFACEHUB_API_TOKEN is set in your .env file")
        return

    # ────────────────────────────────────────────────
    # STEP 3: Classify each post & generate startup ideas
    # ────────────────────────────────────────────────
    print("\n🧠 Analyzing posts for problems & startup ideas...\n")
    db_session = SessionLocal()
    new_count = 0
    merged_count = 0

    valid_categories = [
        "hospital",
        "textile industries",
        "Home service",
        "food restaurant",
        "tech/saas",
        "transportation",
    ]

    for i, post in enumerate(all_posts):
        title_preview = post["title"][:55]
        print(f"[{i+1}/{len(all_posts)}] {title_preview}...")

        classification = classify_post(post, chain)

        if classification and classification.get("is_problem"):
            category = classification.get("category")
            if category in valid_categories:
                # Build the rich startup idea text
                startup_parts = []
                idea_name = classification.get("startup_idea_name", "")
                idea_desc = classification.get("startup_idea_description", "")
                target = classification.get("target_customer", "")
                revenue = classification.get("revenue_model", "")

                if idea_name:
                    startup_parts.append(f"💡 {idea_name}")
                if idea_desc:
                    startup_parts.append(idea_desc)
                if target:
                    startup_parts.append(f"Target: {target}")
                if revenue:
                    startup_parts.append(f"Revenue: {revenue}")

                solution_text = " | ".join(startup_parts) if startup_parts else classification.get("startup_idea_description", "")

                opp_data = {
                    "source_id": post["source_id"],
                    "title": post["title"],
                    "content": post.get("text", ""),
                    "url": post["url"],
                    "source": post["source"],
                    "city": post["city"],
                    "is_problem": True,
                    "category": category,
                    "problem_summary": classification.get("summary", ""),
                    "ai_solution_suggestion": solution_text,
                    "severity_score": classification.get("severity_score", 0),
                    "solvability_score": classification.get("solvability_score", 0),
                }

                try:
                    result = save_opportunity(db_session, opp_data)
                    if result and result.frequency_score and result.frequency_score > 1:
                        merged_count += 1
                        print(f"  → Merged (freq: {result.frequency_score}, trend: {result.trend})")
                    else:
                        new_count += 1
                        print(f"  → NEW: [{category}] {classification.get('summary', '')[:60]}")
                except Exception as e:
                    print(f"  ✗ DB save error: {e}")
                    db_session.rollback()

        # Rate limit for HuggingFace API
        time.sleep(1)

    db_session.close()

    # ────────────────────────────────────────────────
    # STEP 4: Summary
    # ────────────────────────────────────────────────
    print(f"\n{'='*60}")
    print(f"✅ PIPELINE COMPLETE")
    print(f"{'='*60}")
    print(f"  🆕 New opportunities:     {new_count}")
    print(f"  🔄 Merged/deduplicated:   {merged_count}")
    print(f"  📊 Total processed:       {len(all_posts)}")
    print(f"\n  → View dashboard:  http://localhost:5173")
    print(f"  → API endpoint:   http://localhost:8000/api/opportunities")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
