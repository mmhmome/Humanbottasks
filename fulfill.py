"""CLI fuer den Menschen: offene Tasks ansehen und erledigen (MVP-Fulfillment)."""
import sys
import store as q

q.init()

if len(sys.argv) >= 4 and sys.argv[1] == "done":
    q.complete(sys.argv[2], " ".join(sys.argv[3:]))
    print("Erledigt:", sys.argv[2])

rows = q.pending()
if not rows:
    print("Keine offenen Tasks.")
else:
    for r in rows:
        print(f"{r['id']}  [{r['task_type']}]  ${r['max_price_usd']:.2f}  {r['description'][:90]}")
    print("\nErledigen: python fulfill.py done <task_id> <Ergebnis-Text>")
