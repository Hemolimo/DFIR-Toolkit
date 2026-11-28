import csv
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from Evtx.Evtx import Evtx

NS = {"e": "http://schemas.microsoft.com/win/2004/08/events/event"}
FIELDS = ["record_id", "timestamp", "event_id", "provider", "channel", "computer", "level", "event_data"]


def _text(node, path):
    el = node.find(path, NS)
    return el.text if el is not None and el.text is not None else ""


def parse_evtx(path):
    """Yield one dict per event record in an .evtx file."""
    with Evtx(str(path)) as log:
        for record in log.records():
            try:
                root = ET.fromstring(record.xml())
            except ET.ParseError:
                continue
            system = root.find("e:System", NS)
            if system is None:
                continue
            provider = system.find("e:Provider", NS)
            time_created = system.find("e:TimeCreated", NS)
            data = {}
            for i, d in enumerate(root.findall("e:EventData/e:Data", NS)):
                data[d.get("Name") or f"Data{i}"] = d.text or ""
            yield {
                "record_id": _text(system, "e:EventRecordID"),
                "timestamp": time_created.get("SystemTime", "") if time_created is not None else "",
                "event_id": _text(system, "e:EventID"),
                "provider": provider.get("Name", "") if provider is not None else "",
                "channel": _text(system, "e:Channel"),
                "computer": _text(system, "e:Computer"),
                "level": _text(system, "e:Level"),
                "event_data": json.dumps(data, ensure_ascii=False),
            }


def export(events, out_path, fmt="csv"):
    out_path = Path(out_path)
    count = 0
    if fmt == "csv":
        with open(out_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            for ev in events:
                writer.writerow(ev)
                count += 1
    else:
        with open(out_path, "w", encoding="utf-8") as f:
            for ev in events:
                f.write(json.dumps(ev, ensure_ascii=False) + "\n")
                count += 1
    return count
