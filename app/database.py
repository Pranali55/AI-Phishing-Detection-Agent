import sqlite3, json
from app.config import DATABASE_PATH

def conn():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DATABASE_PATH)
    c.row_factory = sqlite3.Row
    return c

def init_db():
    with conn() as c:
        c.execute('''CREATE TABLE IF NOT EXISTS scans(
        id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        sender TEXT, subject TEXT, verdict TEXT, risk_score INTEGER, result_json TEXT)''')

def save_scan(sender, subject, result):
    with conn() as c:
        cur = c.execute("INSERT INTO scans(sender,subject,verdict,risk_score,result_json) VALUES(?,?,?,?,?)",
                        (sender, subject, result["verdict"], result["risk_score"], json.dumps(result)))
        return cur.lastrowid

def get_history(limit=20):
    with conn() as c:
        rows = c.execute("SELECT id,created_at,sender,subject,verdict,risk_score FROM scans ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return [dict(r) for r in rows]
