from flask import Flask, jsonify
import redis
import psycopg2

app = Flask(__name__)

# Redis connection
r = redis.Redis(host="redis", port=6379, decode_responses=True)

# Postgres connection
conn = psycopg2.connect(
    host="db",
    database="demo",
    user="postgres",
    password="postgres"
)

@app.route("/api/count")
def count():
    r.incr("hits")
    return jsonify({"hits": int(r.get("hits"))})

@app.route("/api/db")
def db_check():
    cur = conn.cursor()
    cur.execute("SELECT NOW();")
    result = cur.fetchone()
    return jsonify({"db_time": str(result[0])})

@app.route("/")
def home():
    return jsonify({"message": "Backend running fine!"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)