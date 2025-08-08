import json
from datetime import datetime

# Dummy scraping simulation
def fetch_articles():
    return [
        {"title": "Αθλητική είδηση", "url": "https://example.com/sports", "source": "Sport24"},
        {"title": "Πολιτική είδηση", "url": "https://example.com/politics", "source": "Kathimerini"}
    ]

if __name__ == "__main__":
    articles = fetch_articles()
    with open("articles.json", "w", encoding="utf-8") as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)
    print(f"Scraped {len(articles)} articles at", datetime.now())
