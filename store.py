"""Сохранение JSON-чека."""
import json
import uuid
from datetime import datetime
from pathlib import Path


def save_order(order: dict, folder: Path = Path("orders")) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"order_{datetime.now():%Y%m%d_%H%M%S}_{uuid.uuid4().hex[:6]}.json"
    path.write_text(json.dumps(order, ensure_ascii=False, indent=2), encoding="utf-8")
    return path
