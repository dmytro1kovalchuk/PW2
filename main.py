from fastapi import FastAPI
import psycopg2
import os

app = FastAPI()

DB_NAME = os.getenv("POSTGRES_DB", "mydb")
DB_USER = os.getenv("POSTGRES_USER", "user")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "password")
DB_HOST = "db"
log_path = "/app/logs/shared.log"
os.makedirs(os.path.dirname(log_path), exist_ok=True)
@app.get("/")
def read_root():
    try:
        conn = psycopg2.connect(dbname = DB_NAME, user = DB_USER, password = DB_PASS, host = DB_HOST)
        return {"status": "Connected to PostgreSQL!"}
    except Exception as e:
        return {"status": "Error", "details": str(e)}

@app.post("/write")
def write(content: str):
    try:
        conn = psycopg2.connect(dbname=DB_NAME, user=DB_USER, password=DB_PASS, host=DB_HOST)
        cur = conn.cursor()
        cur.execute("INSERT INTO logs (content) VALUES (%s)", (content,))
        conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        return {"status": "Database Error", "details": str(e)}

    try:
        with open(log_path, "a") as f:
            f.write(f"New log entry: {content}\n")
        status = "Saved to DB and File"
    except Exception as e:
        status = f"Saved to DB, but File Error: {str(e)}"

    return {"status": status, "data": content}
