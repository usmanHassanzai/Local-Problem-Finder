import feedparser

def scrape_rss(feed_url, source_name, city):
    """Scrape an RSS feed and return structured posts."""
    feed = feedparser.parse(feed_url)
    posts = []
    for entry in feed.entries[:15]:
        summary = ""
        if hasattr(entry, "summary"):
            summary = entry.summary
        elif hasattr(entry, "description"):
            summary = entry.description
        else:
            summary = entry.title

        posts.append({
            "source_id": entry.link,
            "title": entry.title,
            "text": summary,
            "url": entry.link,
            "score": 0,
            "source": source_name,
            "city": city,
        })
    return posts


def get_news_feeds(city):
    """
    Returns posts from multiple Pakistani news RSS feeds.
    These are 100% free — no API keys required.
    """
    # Common national feeds (always included)
    national_feeds = [
        ("Dawn National", "https://www.dawn.com/feed"),
        ("Geo News", "https://www.geo.tv/rss/1/0"),
        ("The News Intl", "https://www.thenews.com.pk/rss/1/1"),
        ("Express Tribune", "https://tribune.com.pk/feed"),
        ("ARY News", "https://arynews.tv/feed/"),
    ]

    # City-specific feeds
    city_feeds = {
        "karachi": [
            ("Dawn Karachi", "https://www.dawn.com/feeds/karachi"),
            ("Geo Karachi", "https://www.geo.tv/rss/1/14"),
        ],
        "lahore": [
            ("Dawn Lahore", "https://www.dawn.com/feeds/lahore"),
            ("Geo Lahore", "https://www.geo.tv/rss/1/15"),
        ],
        "islamabad": [
            ("Dawn Islamabad", "https://www.dawn.com/feeds/islamabad"),
            ("Geo Islamabad", "https://www.geo.tv/rss/1/16"),
        ],
    }

    feeds = national_feeds + city_feeds.get(city.lower(), [])

    all_posts = []
    for name, url in feeds:
        try:
            posts = scrape_rss(url, name, city)
            all_posts.extend(posts)
            print(f"  ✓ {name}: {len(posts)} items")
        except Exception as e:
            print(f"  ✗ {name}: {e}")

    return all_posts
