"""humanbottasks MCP-Server: AI-Agenten delegieren Tasks an Menschen.

Der Server exponiert zwei Tools ueber MCP:
  - request_human_task: Agent stellt eine Aufgabe ein
  - get_task_status:   Agent fragt Status/Ergebnis ab

Transport (--transport): stdio (default), streamable-http, sse.

Ein Mensch erledigt die Tasks ueber fulfill.py (CLI).
"""
import os
from mcp.server.fastmcp import FastMCP
import store as q

q.init()
mcp = FastMCP(
    "humanbottasks",
    host=os.environ.get("HBT_HOST", "127.0.0.1"),
    port=int(os.environ.get("HBT_PORT", "8000")),
)

TASK_TYPES = [
    "verification",           # etwas pruefen/verifizieren
    "physical_action",        # physische Handlung (kaufen, verschicken, anrufen, unterschreiben)
    "subjective_judgment",    # subjektives Urteil (klingt natuerlich? ist gut?)
    "ground_truth_labeling",  # Daten labeln / Ground-Truth erzeugen
    "prove_human",            # CAPTCHA / Identitaets-/Konto-Verifikation
]


@mcp.tool()
def request_human_task(task_type: str, description: str, max_price_usd: float = 10.0) -> str:
    """Delegiere eine Aufgabe an einen menschlichen Arbeiter.

    Nutze das fuer alles, was du als KI nicht selbst erledigen kannst:
    physische Aktionen, Verifikation, subjektive Urteile oder Ground-Truth-Labeling.

    Args:
        task_type: Eine von 'verification', 'physical_action', 'subjective_judgment',
                   'ground_truth_labeling', 'prove_human'.
        description: Klare, konkrete Beschreibung der Aufgabe.
        max_price_usd: Maximalpreis in USD, den du bereit bist zu zahlen.

    Returns:
        Eine task_id, mit der du den Status abfragen kannst.
    """
    if task_type not in TASK_TYPES:
        return f"Fehler: task_type muss eine von {TASK_TYPES} sein, nicht '{task_type}'."
    if not description.strip():
        return "Fehler: description darf nicht leer sein."
    tid = q.add_task(task_type, description.strip(), max_price_usd)
    return f"Task angenommen. task_id={tid}. Status: get_task_status('{tid}')."


@mcp.tool()
def get_task_status(task_id: str) -> str:
    """Status und Ergebnis einer delegierten Task abfragen.

    Args:
        task_id: Die task_id aus request_human_task.

    Returns:
        'pending'/'done' plus Ergebnis, wenn fertig.
    """
    t = q.get_task(task_id)
    if not t:
        return f"Unbekannte task_id: {task_id}"
    if t["status"] == "done":
        return f"Fertig. Ergebnis: {t['result']}"
    return f"Status: {t['status']} (Typ: {t['task_type']}, max ${t['max_price_usd']:.2f})"


def main():
    import argparse
    p = argparse.ArgumentParser(description="humanbottasks MCP-Server")
    p.add_argument("--transport", default="stdio",
                   choices=["stdio", "sse", "streamable-http"])
    a = p.parse_args()
    mcp.run(transport=a.transport)


if __name__ == "__main__":
    main()
