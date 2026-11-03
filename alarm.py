"""Task-Eingangs-Alarm: gibt NEUE offene Tasks aus; leere Ausgabe = nichts senden.

Wird als no_agent-Cron-Script genutzt: stdout wird verbatim an Telegram geliefert.
"""
import os
import sqlite3

DB = os.environ.get("HBT_DB") or os.path.join(os.path.expanduser("~"), ".humanbottasks", "tasks.db")
STATE = os.path.join(os.path.expanduser("~"), ".humanbottasks", "reported_ids.txt")


def _load():
    if not os.path.exists(STATE):
        return set()
    with open(STATE, encoding="utf-8") as f:
        return {ln.strip() for ln in f if ln.strip()}


def _save(ids):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    with open(STATE, "w", encoding="utf-8") as f:
        for i in sorted(ids):
            f.write(i + "\n")


def main():
    if not os.path.exists(DB):
        return
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            "SELECT * FROM tasks WHERE status='pending' ORDER BY created_at"
        ).fetchall()
    except sqlite3.OperationalError:
        return
    finally:
        conn.close()

    if not rows:
        return

    reported = _load()
    new = [r for r in rows if r["id"] not in reported]

    # Zustand synchron halten (auch bereits bekannte pending merken)
    _save([r["id"] for r in rows])

    if not new:
        return

    lines = ["\U0001f195 Neue humanbottasks-Task(s):"]
    for r in new:
        lines.append(f"  {r['id']}  [{r['task_type']}]  ${r['max_price_usd']:.2f}")
        lines.append(f"  {r['description']}")
    lines.append("")
    lines.append('Erledigen (im Ordner humanbottasks): python fulfill.py done <task_id> "<Ergebnis>"')
    print("\n".join(lines))


if __name__ == "__main__":
    main()
