# -*- coding: utf-8 -*-
from flask import Flask, jsonify
import psycopg2
import os

app = Flask(__name__)


def get_db_connection():
    conn = psycopg2.connect(
        host="host.docker.internal",  
        port=5432,
        user="postgres",
        password="postgres",
        database="mydb"
    )
    return conn

@app.route('/users')
def users():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users;")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return jsonify(rows)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/')
def index():
    return "Web service is running!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
