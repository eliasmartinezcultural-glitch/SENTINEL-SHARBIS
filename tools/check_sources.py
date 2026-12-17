import json
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sources = json.loads((ROOT / "data/fuentes.json").read_text(encoding="utf-8"))["sources"]
results = []
for source in sources:
    url = source["url"]
    item = {"id": source["id"], "name": source["name"], "url": url, "checked_at": datetime.now(timezone.utc).isoformat()}
    request = urllib.request.Request(url, headers={"User-Agent": "Ocarina-Source-Monitor/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            response.read(512)
            item.update({"reachable": True, "http_status": response.status, "last_modified": response.headers.get("Last-Modified")})
    except urllib.error.HTTPError as exc:
        item.update({"reachable": False, "http_status": exc.code, "error": "HTTP error"})
    except Exception as exc:
        item.update({"reachable": False, "http_status": None, "error": type(exc).__name__})
    results.append(item)
    print(f'{item["id"]}: {item["http_status"] or item.get("error")}')
report = {"checked_at": datetime.now(timezone.utc).isoformat(), "scope": "technical availability only; not content validation", "results": results}
out = ROOT / "source-health.json"
out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
failed = sum(not item["reachable"] for item in results)
summary = Path(__import__("os").environ["GITHUB_STEP_SUMMARY"])
with summary.open("a", encoding="utf-8") as f:
    f.write("## Monitor de disponibilidad de fuentes\n\n")
    f.write(f'- Fuentes revisadas: **{len(results)}**\n- Respuestas no exitosas: **{failed}**\n\n')
    f.write("| Fuente | Estado HTTP | Resultado |\n|---|---:|---|\n")
    for item in results:
        f.write(f'| {item["name"]} | {item["http_status"] or "—"} | {"Accesible" if item["reachable"] else "Revisar"} |\n')
# A failure is reported in the summary but does not fail the whole workflow:
# temporary outages must not block other repository work.
