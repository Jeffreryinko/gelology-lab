#!/usr/bin/env python3
"""
GELOLOGY_LAB V2.0 -> V1.0 Full Release Gatekeeper (audit_release.py)
Validates sync_db.py --strict and all quantitative/qualitative release criteria.
"""

import json
import sqlite3
import sys
from pathlib import Path
from typing import Dict, List, Tuple

import sync_db

ROOT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = ROOT_DIR / "db" / "gelology.db"
CACHE_DIR = ROOT_DIR / "raw" / "api_cache"
PMC_DIR = ROOT_DIR / "raw" / "pmc_fulltext"

THRESHOLDS = {
    "field": 36,
    "concept": 20,
    "paper": 35,
    "claim": 15,
    "evidence": 15,
    "species": 10,
    "animal_behavior": 10,
    "language": 12,
    "translation": 6,
    "history": 12,
    "figure": 15,
    "case": 20,
    "pattern": 20,
    "counterexample": 15,
    "hypothesis": 12,
    "experiment": 6,
    "daily_packet": 30,
}


def check_release() -> int:
    sync_code = sync_db.sync_database(strict=True)
    failures: List[str] = []
    if sync_code != 0:
        failures.append("sync_db.py --strict failed with ERROR integrity issues.")

    conn = sqlite3.connect(DB_PATH)
    counts: Dict[str, int] = dict(
        conn.execute("SELECT entity_type, COUNT(*) FROM entities GROUP BY entity_type").fetchall()
    )

    print("\n=== [audit_release] Entity Counts vs. Thresholds ===")
    for etype, req in THRESHOLDS.items():
        actual = counts.get(etype, 0)
        status = "PASS" if actual >= req else "FAIL"
        print(f"  {etype:<18}: {actual:>3} / {req:<3} [{status}]")
        if actual < req:
            failures.append(f"{etype}: {actual} < {req}")

    # Check active fields & no '초기 스텁'
    field_rows = conn.execute("SELECT id, status, file_path FROM entities WHERE entity_type='field'").fetchall()
    non_active = [r[0] for r in field_rows if r[1] not in ("active", "verified_baseline")]
    stub_fields = []
    for fid, _, fpath in field_rows:
        txt = (ROOT_DIR / fpath).read_text(encoding="utf-8")
        if "초기 스텁" in txt:
            stub_fields.append(fid)
    if non_active:
        failures.append(f"Fields not active ({len(non_active)}): {non_active[:10]}...")
    if stub_fields:
        failures.append(f"Fields still containing '초기 스텁' ({len(stub_fields)}): {stub_fields[:10]}...")

    # Check raw_source existence for papers
    paper_rows = conn.execute("SELECT id, file_path, metadata_json FROM entities WHERE entity_type='paper'").fetchall()
    missing_raw = []
    for pid, fpath, mjson in paper_rows:
        meta = json.loads(mjson)
        rs = meta.get("raw_source")
        if not rs or not (ROOT_DIR / rs).exists():
            missing_raw.append(pid)
    if missing_raw:
        failures.append(f"Papers missing verified raw_source file: {missing_raw}")

    # Check 30 daily packets have <details> rubric block
    packet_rows = conn.execute("SELECT id, file_path FROM entities WHERE entity_type='daily_packet'").fetchall()
    missing_details = []
    for pid, fpath in packet_rows:
        txt = (ROOT_DIR / fpath).read_text(encoding="utf-8")
        if "<details>" not in txt or len(txt) < 1200:
            missing_details.append(pid)
    if missing_details:
        failures.append(f"Daily packets missing <details> rubric or too short: {missing_details[:10]}...")

    # Check 10 books_10vol
    vol_files = sorted((ROOT_DIR / "books_10vol").glob("VOL_*.md"))
    print(f"  {'books_10vol':<18}: {len(vol_files):>3} / 10  [{'PASS' if len(vol_files) >= 10 else 'FAIL'}]")
    if len(vol_files) < 10:
        failures.append(f"books_10vol: {len(vol_files)} < 10")

    # Check dashboard/server.py
    dash_file = ROOT_DIR / "dashboard" / "server.py"
    print(f"  {'dashboard/server':<18}: {'YES' if dash_file.exists() else 'NO '}")
    if not dash_file.exists():
        failures.append("dashboard/server.py missing")

    conn.close()

    print("\n=== [audit_release] Summary ===")
    if failures:
        print(f"RESULT: FAIL ({len(failures)} issues)")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("RESULT: ALL RELEASE GATES PASSED!")
    return 0


if __name__ == "__main__":
    sys.exit(check_release())
