import feedparser

def get_news():
    feed_url = "http://feeds.bbci.co.uk/news/rss.xml"
    feed = feedparser.parse(feed_url)
    articles = []
    for entry in feed.entries:
        articles.append({
            'title': entry.title,
            'description': entry.summary,
            'url': entry.link,
            'publishedAt': entry.published
        })
    return articles