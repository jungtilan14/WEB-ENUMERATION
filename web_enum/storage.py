import json,sqlite3
from pathlib import Path
from datetime import datetime,timezone
DB_PATH=Path(__file__).resolve().parent.parent/"web_enum_history.sqlite3"
def _connect():
    conn=sqlite3.connect(DB_PATH); conn.row_factory=sqlite3.Row; return conn
def init_db():
    with _connect() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS scans (id INTEGER PRIMARY KEY AUTOINCREMENT,target TEXT NOT NULL,created_at TEXT NOT NULL,summary TEXT NOT NULL,results TEXT NOT NULL)")
def save_scan(results:dict)->int:
    with _connect() as conn:
        cur=conn.execute("INSERT INTO scans(target,created_at,summary,results) VALUES(?,?,?,?)",(results["target"],datetime.now(timezone.utc).isoformat(),json.dumps(results.get("summary",{})),json.dumps(results)))
        return int(cur.lastrowid)
def recent_scans(limit:int=100)->list[dict]:
    with _connect() as conn:
        rows=conn.execute("SELECT id,target,created_at,summary FROM scans ORDER BY id DESC LIMIT ?",(limit,)).fetchall()
    return [{"ID":r["id"],"Target":r["target"],"Created":r["created_at"],**json.loads(r["summary"])} for r in rows]
