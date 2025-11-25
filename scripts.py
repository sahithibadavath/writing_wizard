# scripts/db_test.py
import mysql.connector, os, traceback
cfg = {
  'host': os.environ.get('DB_HOST','localhost'),
  'user': os.environ.get('DB_USER','root'),
  'password': os.environ.get('DB_PASSWORD','12345'),
  'database': os.environ.get('DB_NAME','writing_wizard'),
  'port': int(os.environ.get('DB_PORT',3306))
}
try:
    conn = mysql.connector.connect(**cfg)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM submissions")
    print("submissions rows:", cur.fetchone()[0])
    cur.close()
    conn.close()
except Exception as e:
    print("DB test error:", e)
    traceback.print_exc()