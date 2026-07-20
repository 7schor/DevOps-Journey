from flask import Flask
import os
import psycopg2

DB_HOST = os.getenv("DB_HOST", "db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "mysecretpassword")
DB_NAME = os.getenv("DB_NAME", "postgres")

def get_db_connection():
    conn = psycopg2.connect(
      host=DB_HOST,
      user=DB_USER,
      password=DB_PASSWORD,
      dbname=DB_NAME,
    )
    return conn


app = Flask(__name__)

@app.route("/")
def home():
    return "Hi from DevOps Journey v2.0 !"

@app.route("/health")
def health():
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
