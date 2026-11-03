"""SQLite-Task-Queue fuer humanbottasks (minimales MVP)."""
import sqlite3, uuid, time, os

_DB_ENV = os.environ.get("HBT_DB")
DB = _DB_ENV if _DB_ENV else os.path.join(os.path.expanduser("~"), ".humanbottasks", "tasks.db")


def _conn():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c


def init():
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    with _conn() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS tasks (
            id TEXT PRIMARY KEY,
            task_type TEXT NOT NULL,
            description TEXT NOT NULL,
            max_price_usd REAL NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending',
            result TEXT,
            created_at REAL NOT NULL,
            completed_at REAL
        )""")


def add_task(task_type, description, max_price_usd):
    tid = uuid.uuid4().hex[:12]
    with _conn() as c:
        c.execute(
            "INSERT INTO tasks (id, task_type, description, max_price_usd, status, created_at) VALUES (?,?,?,?,?,?)",
            (tid, task_type, description, max_price_usd, "pending", time.time()),
        )
    return tid


def get_task(tid):
    with _conn() as c:
        return c.execute("SELECT * FROM tasks WHERE id=?", (tid,)).fetchone()


def pending():
    with _conn() as c:
        return c.execute("SELECT * FROM tasks WHERE status='pending' ORDER BY created_at").fetchall()


def complete(tid, result):
    with _conn() as c:
        c.execute(
            "UPDATE tasks SET status='done', result=?, completed_at=? WHERE id=?",
            (result, time.time(), tid),
        )
