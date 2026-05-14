from fastapi import FastAPI, responses
import psycopg2
import os

app = FastAPI()

DB_NAME = os.getenv("POSTGRES_DB", "mydb")
DB_USER = os.getenv("POSTGRES_USER", "user")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "password")
DB_HOST = "db"


@app.get("/")
def view_logs():
    try:
        conn = psycopg2.connect(dbname=DB_NAME, user=DB_USER, password=DB_PASS, host=DB_HOST)
        cur = conn.cursor()
        cur.execute("SELECT id, content, created_at FROM logs ORDER BY created_at DESC")
        rows = cur.fetchall()

        html_content = "<h1>Admin Log Viewer</h1><table border='1'><tr><th>ID</th><th>Content</th><th>Date</th></tr>"
        for row in rows:
            html_content += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td></tr>"
        html_content += "</table>"

        cur.close()
        conn.close()
        return responses.HTMLResponse(content=html_content)
    except Exception as e:
        return {"error": str(e)}