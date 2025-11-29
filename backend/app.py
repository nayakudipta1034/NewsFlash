from flask import Flask, jsonify
import sqlite3
from database import init_db

app = Flask(__name__)
init_db()

@app.route('/news')
def news():
    conn = sqlite3.connect('news.db')
    c = conn.cursor()
    c.execute("SELECT * FROM news ORDER BY published_at DESC LIMIT 50")
    rows = c.fetchall()
    conn.close()
    return jsonify(rows)

if __name__ == '__main__':
    app.run(debug=True)
