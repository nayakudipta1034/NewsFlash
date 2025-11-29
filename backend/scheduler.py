import schedule
import time
from fetch_news import get_news
from database import store_articles

def job():
    articles = get_news()
    store_articles(articles)

def run_scheduler():
    schedule.every(1).hour.do(job)
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == '__main__':
    run_scheduler()
