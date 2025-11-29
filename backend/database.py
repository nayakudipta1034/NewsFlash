import sqlite3

def init_db():
    conn = sqlite3.connect('news.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS news (
        title TEXT,
        description TEXT,
        url TEXT,
        published_at TEXT
    )''')
    conn.commit()
    conn.close()
    

def store_articles(articles):
    conn = sqlite3.connect('news.db')
    c = conn.cursor()
    for a in articles:
        c.execute("INSERT INTO news VALUES (?, ?, ?, ?)", 
            (a['title'], a['description'], a['url'], a['publishedAt']))
    conn.commit()
    conn.close()