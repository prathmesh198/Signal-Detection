import feedparser

def fetch_news(company):
    url = f"https://news.google.com/rss/search?q={company}+hiring+India"
    feed = feedparser.parse(url)

    articles = []
    for entry in feed.entries:
        articles.append({
            "title": entry.title,
            "link": entry.link,
            "summary": entry.summary
        })
    return articles