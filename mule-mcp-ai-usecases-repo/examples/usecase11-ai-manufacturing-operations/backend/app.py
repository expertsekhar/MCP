"""Read-only manufacturing operations demo API."""
import json
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, HTTPException, Query

DATA = json.loads((Path(__file__).resolve().parents[1] / "data" / "manufacturing.json").read_text(encoding="utf-8"))
app = FastAPI(title="AI Manufacturing Operations API", version="1.0.0",
              description="Synthetic read-only production, downtime, quality and OEE data.")

def _find(items, key, value, label):
    result = next((x for x in items if x[key] == value), None)
    if result is None:
        raise HTTPException(status_code=404, detail=f"{label} not found")
    return result

def _oee(line):
    planned = line["planned_minutes"]
    operating = line["operating_minutes"]
    total = line["total_count"]
    availability = operating / planned if planned else 0
    performance = (line["ideal_cycle_seconds"] * total) / (operating * 60) if operating else 0
    quality = line["good_count"] / total if total else 0
    # Cap displayed performance at 100% to avoid misleading aggregate percentages
    # when fixture cycle-time assumptions and counts are not perfectly calibrated.
    performance_display = min(performance, 1.0)
    return {
        "line_id": line["line_id"],
        "availability": round(availability, 4),
        "performance_raw": round(performance, 4),
        "performance": round(performance_display, 4),
        "quality": round(quality, 4),
        "oee": round(availability * performance_display * quality, 4),
        "planned_minutes": planned, "operating_minutes": operating,
        "total_count": total, "good_count": line["good_count"]
    }

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "manufacturing-operations", "mode": "synthetic-read-only"}

@app.get("/api/production/lines")
def list_lines():
    return {"count": len(DATA["lines"]), "items": DATA["lines"]}

@app.get("/api/production/lines/{line_id}")
def get_line(line_id: str):
    return _find(DATA["lines"], "line_id", line_id, "Production line")

@app.get("/api/work-orders")
def list_work_orders(status: Optional[str] = None):
    rows = DATA["work_orders"]
    if status:
        rows = [w for w in rows if w["status"] == status]
    return {"count": len(rows), "items": rows}

@app.get("/api/work-orders/{work_order_id}")
def get_work_order(work_order_id: str):
    return _find(DATA["work_orders"], "work_order_id", work_order_id, "Work order")

@app.get("/api/downtime")
def list_downtime(line_id: Optional[str] = None, status: Optional[str] = None):
    rows = DATA["downtime"]
    if line_id:
        rows = [d for d in rows if d["line_id"] == line_id]
    if status:
        rows = [d for d in rows if d["status"] == status]
    return {"count": len(rows), "items": rows}

@app.get("/api/quality/defects")
def list_defects(severity: Optional[str] = None):
    rows = DATA["defects"]
    if severity:
        rows = [d for d in rows if d["severity"] == severity]
    return {"count": len(rows), "items": rows}

@app.get("/api/oee")
def oee_snapshot(line_id: Optional[str] = None):
    lines = DATA["lines"]
    if line_id:
        lines = [_find(lines, "line_id", line_id, "Production line")]
    rows = [_oee(line) for line in lines]
    return {"count": len(rows), "items": rows}

@app.get("/api/manufacturing/exceptions")
def manufacturing_exceptions():
    exceptions = []
    for wo in DATA["work_orders"]:
        if wo["status"] == "at_risk":
            exceptions.append({"type":"work_order_at_risk","severity":"high","reference":wo["work_order_id"],"line_id":wo["line_id"],"detail":"Work order is flagged at risk in the fixture."})
    for event in DATA["downtime"]:
        if event["status"] == "open":
            exceptions.append({"type":"open_downtime","severity":event["impact"],"reference":event["event_id"],"line_id":event["line_id"],"detail":event["reason"]})
    for defect in DATA["defects"]:
        if defect["status"] == "open" and defect["severity"] in ("major", "critical"):
            exceptions.append({"type":"quality_defect","severity":defect["severity"],"reference":defect["defect_id"],"line_id":defect["line_id"],"detail":defect["category"]})
    return {"count": len(exceptions), "items": exceptions,
            "disclaimer":"Fixture-based operational signals; validate against plant systems and procedures."}
