"""Utility script to read stored submissions from the MySQL database."""
import os
import mysql.connector

DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', ''),
    'database': os.environ.get('DB_NAME', 'writing_wizard')
}

def main():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cur = conn.cursor()
        cur.execute('SELECT id, created_at, sentiment, confidence, word_count, keywords, LEFT(text,200) FROM submissions ORDER BY created_at DESC LIMIT 50')
        rows = cur.fetchall()
        for r in rows:
            print(r)
        cur.close()
        conn.close()
    except Exception as e:
        print('DB error:', e)

if __name__ == '__main__':
    main()
