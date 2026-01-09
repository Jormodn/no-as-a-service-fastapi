# Reasons API

Kleine FastAPI-Anwendung, die für beliebige Pfade eine zufällige Zeile aus `reasons.json` zurückgibt.

Installieren:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Starten:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Beispiel:

GET http://localhost:8000/irgend/ein/pfad

Antwort:

```json
{
  "address": "/irgend/ein/pfad",
  "reason": "Weil es keinen Spaß macht."
}
```
