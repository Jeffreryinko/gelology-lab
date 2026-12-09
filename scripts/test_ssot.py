#!/usr/bin/env python3
"""
GELOLOGY_LAB V2.0 — PHASE D SSOT Many-to-Many & Integrity Verification Test
Runs an isolated test using temporary sample entities against sync_db.py
without polluting the production corpus/ directory.
"""

import shutil
import sqlite3
import tempfile
from pathlib import Path

import sync_db


def main() -> None:
    prod_root = Path(__file__).resolve().parent.parent
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp)
        shutil.copytree(prod_root / "corpus", tmp_root / "corpus")
        (tmp_root / "daily_packets").mkdir(parents=True, exist_ok=True)
        (tmp_root / "db").mkdir(parents=True, exist_ok=True)

        # Create sample concept linked to G01 and G08
        (tmp_root / "corpus/concepts/CON-9999.md").write_text(
            """---
id: "CON-9999"
entity_type: "concept"
title: "샘플 개념: 양성 위반 (Sample: Benign Violation)"
status: "sample_test"
fields: ["G01", "G08"]
links:
  - target_id: "SRC-9999"
    relation_type: "supported_by"
  - target_id: "PAT-9999"
    relation_type: "instantiated_in"
created_at: "2026-12-09"
updated_at: "2026-12-09"
---
# CON-9999 Sample
""",
            encoding="utf-8",
        )

        # Create sample paper with verification_scope
        (tmp_root / "corpus/papers/SRC-9999.md").write_text(
            """---
id: "SRC-9999"
entity_type: "paper"
title: "Sample Paper"
status: "sample_test"
verification_scope: "abstract_only"
fields: ["G08", "G36"]
links: []
created_at: "2026-12-09"
updated_at: "2026-12-09"
---
# SRC-9999 Sample
""",
            encoding="utf-8",
        )

        # Create sample pattern with all 7 orthogonal layers
        (tmp_root / "corpus/patterns/PAT-9999.md").write_text(
            """---
id: "PAT-9999"
entity_type: "pattern"
title: "샘플 패턴: 기대 위반-재해석"
status: "sample_test"
fields: ["G08", "G23"]
links:
  - target_id: "CON-9999"
    relation_type: "operates_on"
L1_physio_acoustic: ["voiced_laughter_burst"]
L2_modality_channel: ["auditory_verbal"]
L3_cognitive_mechanism: ["incongruity_resolution", "benign_violation"]
L4_temporal_delivery: ["setup_pause_punchline"]
L5_linguistic_semiotic: ["lexical_ambiguity"]
L6_social_function: ["ingroup_bonding"]
L7_genre_register: ["standup_comedy"]
created_at: "2026-12-09"
updated_at: "2026-12-09"
---
# PAT-9999 Sample
""",
            encoding="utf-8",
        )

        # Point sync_db module to temp workspace
        orig_root, orig_corpus, orig_packets, orig_db = (
            sync_db.ROOT_DIR,
            sync_db.CORPUS_DIR,
            sync_db.PACKETS_DIR,
            sync_db.DB_PATH,
        )
        try:
            sync_db.ROOT_DIR = tmp_root
            sync_db.CORPUS_DIR = tmp_root / "corpus"
            sync_db.PACKETS_DIR = tmp_root / "daily_packets"
            sync_db.DB_PATH = tmp_root / "db" / "gelology.db"

            exit_code = sync_db.sync_database(strict=True)
            assert exit_code == 0, f"Expected strict exit_code 0, got {exit_code}"

            conn = sqlite3.connect(sync_db.DB_PATH)

            # Test 1: Many-to-many query for G08
            g08_entities = conn.execute(
                """
                SELECT e.id, e.entity_type, e.title, l.relation_type
                FROM entity_links l
                JOIN entities e ON e.id = l.source_id
                WHERE l.target_id = 'G08'
                ORDER BY e.id
                """
            ).fetchall()
            assert len(g08_entities) == 3, f"Expected 3 entities linked to G08, got {g08_entities}"

            # Test 2: Orthogonal layer query
            ortho_hits = conn.execute(
                """
                SELECT e.id, e.title, o.layer_key, o.layer_value
                FROM orthogonal_layers o
                JOIN entities e ON e.id = o.entity_id
                WHERE o.layer_key = 'L3_cognitive_mechanism' AND o.layer_value = 'benign_violation'
                """
            ).fetchall()
            assert len(ortho_hits) == 1 and ortho_hits[0][0] == "PAT-9999"

            # Test 3: Bidirectional/multi-hop join (CON-9999 -> PAT-9999 -> L7)
            multi_hop = conn.execute(
                """
                SELECT l.source_id, l.relation_type, l.target_id, o.layer_value
                FROM entity_links l
                JOIN orthogonal_layers o ON o.entity_id = l.target_id
                WHERE l.source_id = 'CON-9999' AND o.layer_key = 'L7_genre_register'
                """
            ).fetchall()
            assert multi_hop == [("CON-9999", "instantiated_in", "PAT-9999", "standup_comedy")]

            conn.close()
            print("[test_ssot] ALL PASSED: Many-to-many entity_links, 7-orthogonal-layers, and multi-hop joins verified.")
        finally:
            sync_db.ROOT_DIR, sync_db.CORPUS_DIR, sync_db.PACKETS_DIR, sync_db.DB_PATH = (
                orig_root,
                orig_corpus,
                orig_packets,
                orig_db,
            )


if __name__ == "__main__":
    main()
