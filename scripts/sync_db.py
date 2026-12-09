#!/usr/bin/env python3
"""
GELOLOGY_LAB V2.0 — Unidirectional SSOT Sync & Integrity Validator
Parses YAML Frontmatter from Markdown files under corpus/ (and daily_packets/)
and cleanly rebuilds db/gelology.db.
"""

import argparse
import json
import sqlite3
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
CORPUS_DIR = ROOT_DIR / "corpus"
PACKETS_DIR = ROOT_DIR / "daily_packets"
DB_PATH = ROOT_DIR / "db" / "gelology.db"

VALID_VERIFICATION_SCOPES = {
    "full_text_verified",
    "partial_text",
    "abstract_only",
    "metadata_only",
}

ORTHOGONAL_LAYER_KEYS = [
    "L1_physio_acoustic",
    "L2_modality_channel",
    "L3_cognitive_mechanism",
    "L4_temporal_delivery",
    "L5_linguistic_semiotic",
    "L6_social_function",
    "L7_genre_register",
]

ENTITY_PREFIX_MAP = {
    "field": "G",
    "question": "RQ-",
    "concept": "CON-",
    "paper": "SRC-",
    "history": "HIS-",
    "claim": "CLM-",
    "evidence": "EVD-",
    "counterexample": "CEX-",
    "pattern": "PAT-",
    "species": "SPC-",
    "animal_behavior": "ANI-",
    "language": "LNG-",
    "culture": "CUL-",
    "translation": "TRN-",
    "figure": "FIG-",
    "case": "CAS-",
    "hypothesis": "HY-",
    "experiment": "EXP-",
    "idea": "IDA-",
    "daily_packet": "EDU-DAY",
    "learning_record": "LRN-",
}



def parse_frontmatter(md_path: Path) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    text = md_path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None, "Missing YAML frontmatter opening '---'"
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, "Malformed YAML frontmatter (missing closing '---')"
    try:
        data = yaml.safe_load(parts[1])
    except yaml.YAMLError as exc:
        return None, f"YAML parse error: {exc}"
    if not isinstance(data, dict):
        return None, "YAML frontmatter must be a mapping"
    return data, None


def init_db(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        DROP TABLE IF EXISTS integrity_issues;
        DROP TABLE IF EXISTS orthogonal_layers;
        DROP TABLE IF EXISTS entity_links;
        DROP TABLE IF EXISTS fields;
        DROP TABLE IF EXISTS entities;

        CREATE TABLE entities (
            id TEXT PRIMARY KEY,
            entity_type TEXT NOT NULL,
            title TEXT,
            status TEXT,
            verification_scope TEXT,
            file_path TEXT NOT NULL,
            metadata_json TEXT,
            updated_at TEXT
        );

        CREATE TABLE fields (
            code TEXT PRIMARY KEY,
            name_ko TEXT NOT NULL,
            name_en TEXT,
            division TEXT NOT NULL,
            division_name TEXT,
            is_new_v2 INTEGER DEFAULT 0,
            file_path TEXT NOT NULL
        );

        CREATE TABLE entity_links (
            source_id TEXT NOT NULL,
            target_id TEXT NOT NULL,
            relation_type TEXT NOT NULL,
            PRIMARY KEY (source_id, target_id, relation_type)
        );

        CREATE INDEX idx_entity_links_source ON entity_links (source_id);
        CREATE INDEX idx_entity_links_target ON entity_links (target_id);
        CREATE INDEX idx_entity_links_rel ON entity_links (relation_type);

        CREATE TABLE orthogonal_layers (
            entity_id TEXT NOT NULL,
            layer_key TEXT NOT NULL,
            layer_value TEXT NOT NULL,
            PRIMARY KEY (entity_id, layer_key, layer_value)
        );

        CREATE INDEX idx_ortho_key_val ON orthogonal_layers (layer_key, layer_value);

        CREATE TABLE integrity_issues (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            severity TEXT NOT NULL,
            entity_id TEXT,
            file_path TEXT NOT NULL,
            message TEXT NOT NULL
        );
        """
    )


def collect_markdown_files() -> List[Path]:
    files: List[Path] = []
    if CORPUS_DIR.exists():
        files.extend(sorted(CORPUS_DIR.rglob("*.md")))
    if PACKETS_DIR.exists():
        files.extend(sorted(PACKETS_DIR.glob("DAY_*_STUDY_INPUT.md")))
    return files


def sync_database(strict: bool = False) -> int:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    init_db(conn)

    issues: List[Tuple[str, Optional[str], str, str]] = []
    seen_ids: Dict[str, str] = {}
    pending_links: List[Tuple[str, str, str, str]] = []

    md_files = collect_markdown_files()
    for md_path in md_files:
        rel_path = str(md_path.relative_to(ROOT_DIR))
        meta, err = parse_frontmatter(md_path)
        if err or meta is None:
            issues.append(("ERROR", None, rel_path, err or "Unknown frontmatter error"))
            continue

        entity_id = meta.get("id")
        entity_type = meta.get("entity_type")
        if not entity_id or not entity_type:
            issues.append(
                ("ERROR", str(entity_id) if entity_id else None, rel_path, "Missing required 'id' or 'entity_type'")
            )
            continue

        entity_id = str(entity_id).strip()
        entity_type = str(entity_type).strip()

        expected_prefix = ENTITY_PREFIX_MAP.get(entity_type)
        if expected_prefix is None:
            issues.append(("WARNING", entity_id, rel_path, f"Unknown entity_type '{entity_type}'"))
        elif not entity_id.startswith(expected_prefix):
            issues.append(
                ("WARNING", entity_id, rel_path, f"ID '{entity_id}' does not match prefix '{expected_prefix}' for '{entity_type}'")
            )

        if entity_id in seen_ids:
            issues.append(
                ("ERROR", entity_id, rel_path, f"Duplicate entity ID '{entity_id}' (already in {seen_ids[entity_id]})")
            )
            continue
        seen_ids[entity_id] = rel_path

        verification_scope = meta.get("verification_scope")
        if entity_type == "paper":
            if not verification_scope:
                issues.append(("ERROR", entity_id, rel_path, "Paper entity missing required 'verification_scope'"))
            elif verification_scope not in VALID_VERIFICATION_SCOPES:
                issues.append(
                    ("ERROR", entity_id, rel_path, f"Invalid verification_scope '{verification_scope}'")
                )

        conn.execute(
            """
            INSERT INTO entities (id, entity_type, title, status, verification_scope, file_path, metadata_json, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                entity_id,
                entity_type,
                meta.get("title"),
                meta.get("status"),
                verification_scope,
                rel_path,
                json.dumps(meta, ensure_ascii=False),
                str(meta.get("updated_at", "")),
            ),
        )

        if entity_type == "field":
            conn.execute(
                """
                INSERT INTO fields (code, name_ko, name_en, division, division_name, is_new_v2, file_path)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    str(meta.get("code", entity_id)),
                    str(meta.get("name_ko", meta.get("title", entity_id))),
                    meta.get("name_en"),
                    str(meta.get("division", "")),
                    meta.get("division_name"),
                    1 if meta.get("is_new_v2") else 0,
                    rel_path,
                ),
            )

        # Shorthand 'fields' list -> belongs_to_field links
        field_refs = meta.get("fields") or []
        if isinstance(field_refs, list):
            for f_id in field_refs:
                pending_links.append((entity_id, str(f_id).strip(), "belongs_to_field", rel_path))

        # Explicit 'links' list
        links = meta.get("links") or []
        if isinstance(links, list):
            for link in links:
                if isinstance(link, dict) and link.get("target_id") and link.get("relation_type"):
                    pending_links.append(
                        (
                            entity_id,
                            str(link["target_id"]).strip(),
                            str(link["relation_type"]).strip(),
                            rel_path,
                        )
                    )
                else:
                    issues.append(("WARNING", entity_id, rel_path, f"Malformed link entry: {link}"))

        # 7 Orthogonal Layers enforcement for pattern & case
        if entity_type in {"pattern", "case"}:
            for layer_key in ORTHOGONAL_LAYER_KEYS:
                vals = meta.get(layer_key)
                if vals is None or not isinstance(vals, list):
                    issues.append(
                        ("ERROR", entity_id, rel_path, f"Missing or non-list orthogonal layer '{layer_key}'")
                    )
                    continue
                for v in vals:
                    conn.execute(
                        "INSERT OR IGNORE INTO orthogonal_layers (entity_id, layer_key, layer_value) VALUES (?, ?, ?)",
                        (entity_id, layer_key, str(v).strip()),
                    )

    # Validate & insert links
    for src_id, tgt_id, rel_type, src_path in pending_links:
        if tgt_id not in seen_ids:
            issues.append(
                ("ERROR", src_id, src_path, f"Broken link: target_id '{tgt_id}' (rel={rel_type}) does not exist")
            )
        conn.execute(
            "INSERT OR IGNORE INTO entity_links (source_id, target_id, relation_type) VALUES (?, ?, ?)",
            (src_id, tgt_id, rel_type),
        )

    for sev, eid, fpath, msg in issues:
        conn.execute(
            "INSERT INTO integrity_issues (severity, entity_id, file_path, message) VALUES (?, ?, ?, ?)",
            (sev, eid, fpath, msg),
        )

    conn.commit()

    entity_count = conn.execute("SELECT COUNT(*) FROM entities").fetchone()[0]
    field_count = conn.execute("SELECT COUNT(*) FROM fields").fetchone()[0]
    link_count = conn.execute("SELECT COUNT(*) FROM entity_links").fetchone()[0]
    ortho_count = conn.execute("SELECT COUNT(*) FROM orthogonal_layers").fetchone()[0]
    conn.close()

    print(f"[sync_db] Rebuilt {DB_PATH.relative_to(ROOT_DIR)}")
    print(f"  - Entities indexed : {entity_count} (Fields: {field_count})")
    print(f"  - Entity links     : {link_count}")
    print(f"  - Orthogonal tags  : {ortho_count}")
    print(f"  - Integrity issues : {len(issues)}")
    for sev, eid, fpath, msg in issues:
        print(f"    [{sev}] ({eid or '-'}) {fpath}: {msg}")

    error_count = sum(1 for sev, *_ in issues if sev == "ERROR")
    if strict and error_count > 0:
        return 1
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="GELOLOGY_LAB Unidirectional SSOT DB Sync")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if any ERROR integrity issue exists")
    args = parser.parse_args()
    return sync_database(strict=args.strict)


if __name__ == "__main__":
    sys.exit(main())
