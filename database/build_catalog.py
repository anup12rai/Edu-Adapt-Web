"""Regenerate the SQL catalog after editing catalog.json."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
courses = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
lines = ["-- Generated from catalog.json.",
         "CREATE TABLE IF NOT EXISTS syllabus_catalog (code VARCHAR(20) PRIMARY KEY, payload LONGTEXT NOT NULL);"]
for course in courses:
    code = course["code"].encode("utf-8").hex()
    payload = json.dumps(course, ensure_ascii=False).encode("utf-8").hex()
    lines.append(f"INSERT INTO syllabus_catalog(code,payload) VALUES(CONVERT(0x{code} USING utf8mb4),"
                 f"CONVERT(0x{payload} USING utf8mb4)) ON DUPLICATE KEY UPDATE payload=VALUES(payload);")
(root / "tu_bca_syllabus.sql").write_text("\n".join(lines) + "\n", encoding="utf-8")
