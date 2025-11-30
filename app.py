from flask import Flask, request, redirect, jsonify, render_template
import sqlite3
import string
import random

app = Flask(__name__)

# -------------------- DATABASE INITIALIZATION --------------------
def init_db():
    conn = sqlite3.connect('urls.db')
    conn.execute('CREATE TABLE IF NOT EXISTS urls (id INTEGER PRIMARY KEY, short_code TEXT UNIQUE, long_url TEXT)')
    conn.close()

# -------------------- SHORT CODE GENERATOR --------------------
def generate_unique_short_code():
    conn = sqlite3.connect('urls.db')
    while True:
        code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
        cursor = conn.execute("SELECT 1 FROM urls WHERE short_code = ?", (code,))
        if not cursor.fetchone():
            conn.close()
            return code

# -------------------- FRONTEND ROUTE --------------------
@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        long_url = request.form['long_url']
        short_code = generate_unique_short_code()

        conn = sqlite3.connect('urls.db')
        conn.execute("INSERT INTO urls (short_code, long_url) VALUES (?, ?)", (short_code, long_url))
        conn.commit()
        conn.close()

        short_url = request.host_url + short_code
        return render_template('index.html', short_url=short_url)

    return render_template('index.html')

# -------------------- REDIRECT ROUTE --------------------
@app.route('/<short_code>')
def redirect_to_url(short_code):
    conn = sqlite3.connect('urls.db')
    cursor = conn.execute("SELECT long_url FROM urls WHERE short_code = ?", (short_code,))
    row = cursor.fetchone()
    conn.close()

    if row:
        return redirect(row[0])
    return jsonify({'error': 'Short URL not found'}), 404

# -------------------- API ENDPOINT --------------------
@app.route('/api/shorten', methods=['POST'])
def api_shorten_url():
    data = request.get_json()

    if not data or 'long_url' not in data:
        return jsonify({'error': 'Missing long_url field'}), 400

    long_url = data['long_url']
    short_code = generate_unique_short_code()

    conn = sqlite3.connect('urls.db')
    conn.execute("INSERT INTO urls (short_code, long_url) VALUES (?, ?)", (short_code, long_url))
    conn.commit()
    conn.close()

    short_url = request.host_url + short_code
    return jsonify({'short_url': short_url}), 201

# -------------------- MAIN --------------------
if __name__ == '__main__':
    init_db()
    app.run(debug=True)
