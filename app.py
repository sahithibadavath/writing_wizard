import os
import traceback
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from joblib import load
from model_utils import word_count, simple_keywords

app = Flask(__name__)

# DB config: prefer environment variables, fallback to simple defaults
DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', '12345'),
    'database': os.environ.get('DB_NAME', 'writing_wizard'),
    'port': int(os.environ.get('DB_PORT', 3306)),
}

# ✅ ML model path
MODEL_PATH = 'model/sentiment_pipeline.joblib'

try:
    model = load(MODEL_PATH)
except Exception:
    model = None

STOPWORDS = set(["the", "and", "is", "in", "it", "of", "a", "to"])

def get_db_conn():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    text = request.form.get('text', '').strip()
    if not text:
        return redirect(url_for('index'))

    # ✅ Word count
    wc = word_count(text)

    # ✅ Predict sentiment
    sentiment = None
    confidence = None
    if model is not None:
        probs = model.predict_proba([text])[0]
        pred = model.predict([text])[0]
        confidence = float(max(probs))
        if confidence < 0.6:
            sentiment = 'Neutral'
        else:
            sentiment = 'Positive' if pred == 1 else 'Negative'
    else:
        sentiment = 'Unknown'

    # ✅ Extract keywords
    keywords = ", ".join(simple_keywords(text, topn=5, stopwords=STOPWORDS))

    # ✅ Save to MySQL
    try:
        conn = get_db_conn()
        cur = conn.cursor()
        sql = ("INSERT INTO submissions (text, sentiment, confidence, word_count, keywords) "
               "VALUES (%s, %s, %s, %s, %s)")
        cur.execute(sql, (text, sentiment, confidence, wc, keywords))
        conn.commit()
        inserted_id = cur.lastrowid
        cur.close()
        conn.close()
    except Exception as e:
        print("DB error:", e)
        traceback.print_exc()
        inserted_id = None

    if inserted_id:
        return redirect(url_for('results', submission_id=inserted_id))

    return render_template('results.html', submission={
        'id': None,
        'text': text,
        'sentiment': sentiment,
        'confidence': confidence,
        'word_count': wc,
        'keywords': keywords
    })

@app.route('/results/<int:submission_id>')
def results(submission_id):
    try:
        conn = get_db_conn()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM submissions WHERE id=%s", (submission_id,))
        row = cur.fetchone()
        cur.close()
        conn.close()
    except Exception as e:
        print("DB error:", e)
        traceback.print_exc()
        row = None

    if not row:
        return f"No submission found with id {submission_id}", 404

    return render_template('results.html', submission=row)

if __name__ == '__main__':
    app.run(debug=True)
