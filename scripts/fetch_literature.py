#!/usr/bin/env python3
"""
GELOLOGY_LAB V2.0 — API Original Caching Literature Collector
Queries OpenAlex, Crossref, and PubMed E-utilities, saves raw JSON with timestamps
under raw/api_cache/, and prints only verified bibliographic metadata.
Never fabricates unverified DOI/year/authors.
"""

import argparse
import datetime as dt
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List

ROOT_DIR = Path(__file__).resolve().parent.parent
CACHE_DIR = ROOT_DIR / "raw" / "api_cache"
USER_AGENT = "GELOLOGY_LAB/2.0 (mailto:research@gelology-lab.local)"


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "_", text.strip().lower()).strip("_")
    return s[:40] or "query"


def fetch_json(url: str) -> Dict[str, Any]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def save_cache(source: str, query: str, payload: Any) -> Path:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    out = CACHE_DIR / f"{ts}_{source}_{slugify(query)}.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return out


def reconstruct_openalex_abstract(inv_idx: Any) -> str:
    if not isinstance(inv_idx, dict) or not inv_idx:
        return ""
    pos_map: Dict[int, str] = {}
    for word, positions in inv_idx.items():
        if isinstance(positions, list):
            for p in positions:
                pos_map[int(p)] = word
    if not pos_map:
        return ""
    return " ".join(pos_map[i] for i in sorted(pos_map))


def query_openalex(query: str, rows: int) -> List[Dict[str, Any]]:
    url = (
        f"https://api.openalex.org/works?search={urllib.parse.quote(query)}"
        f"&per-page={rows}&sort=cited_by_count:desc"
    )
    data = fetch_json(url)
    cache_path = save_cache("openalex", query, data)
    results = []
    for w in data.get("results", []):
        authors = [
            a.get("author", {}).get("display_name")
            for a in (w.get("authorships") or [])
            if a.get("author", {}).get("display_name")
        ]
        abs_text = reconstruct_openalex_abstract(w.get("abstract_inverted_index"))
        oa = w.get("open_access") or {}
        results.append(
            {
                "source": "openalex",
                "cache_file": str(cache_path.relative_to(ROOT_DIR)),
                "title": w.get("title") or "unverified",
                "authors": authors or ["unverified"],
                "year": w.get("publication_year") or "unverified",
                "doi": w.get("doi") or "unverified",
                "url": oa.get("oa_url") or w.get("id") or "unverified",
                "cited_by_count": w.get("cited_by_count"),
                "has_abstract": bool(abs_text),
                "abstract_full": abs_text,
            }
        )
    return results


def query_openalex_doi(doi: str) -> Dict[str, Any]:
    clean_doi = doi.replace("https://doi.org/", "").strip()
    url = f"https://api.openalex.org/works/https://doi.org/{urllib.parse.quote(clean_doi, safe='')}"
    w = fetch_json(url)
    abs_text = reconstruct_openalex_abstract(w.get("abstract_inverted_index"))
    w["reconstructed_abstract"] = abs_text
    cache_path = save_cache("openalex_doi", clean_doi, w)
    authors = [
        a.get("author", {}).get("display_name")
        for a in (w.get("authorships") or [])
        if a.get("author", {}).get("display_name")
    ]
    oa = w.get("open_access") or {}
    return {
        "source": "openalex_doi",
        "cache_file": str(cache_path.relative_to(ROOT_DIR)),
        "title": w.get("title") or "unverified",
        "authors": authors or ["unverified"],
        "year": w.get("publication_year") or "unverified",
        "doi": w.get("doi") or clean_doi,
        "url": oa.get("oa_url") or w.get("id") or "unverified",
        "cited_by_count": w.get("cited_by_count"),
        "has_abstract": bool(abs_text),
        "abstract_full": abs_text,
    }


def query_crossref(query: str, rows: int) -> List[Dict[str, Any]]:
    url = (
        f"https://api.crossref.org/works?query={urllib.parse.quote(query)}"
        f"&rows={rows}&sort=score&order=desc"
    )
    data = fetch_json(url)
    cache_path = save_cache("crossref", query, data)
    results = []
    for item in data.get("message", {}).get("items", []):
        titles = item.get("title") or []
        title = titles[0] if titles else "unverified"
        authors = []
        for a in item.get("author") or []:
            name = f"{a.get('given', '')} {a.get('family', '')}".strip()
            if name:
                authors.append(name)
        issued = item.get("issued", {}).get("date-parts", [[None]])[0]
        year = issued[0] if issued and issued[0] else "unverified"
        abs_raw = re.sub(r"<[^>]+>", " ", item.get("abstract") or "").strip()
        results.append(
            {
                "source": "crossref",
                "cache_file": str(cache_path.relative_to(ROOT_DIR)),
                "title": title,
                "authors": authors or ["unverified"],
                "year": year,
                "doi": item.get("DOI") or "unverified",
                "url": item.get("URL") or "unverified",
                "cited_by_count": item.get("is-referenced-by-count"),
                "has_abstract": bool(abs_raw),
                "abstract_snippet": abs_raw[:300] if abs_raw else "",
            }
        )
    return results


def query_pubmed(query: str, rows: int) -> List[Dict[str, Any]]:
    esearch_url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"
        f"db=pubmed&term={urllib.parse.quote(query)}&retmax={rows}&retmode=json&sort=relevance"
    )
    es = fetch_json(esearch_url)
    ids = es.get("esearchresult", {}).get("idlist", [])
    if not ids:
        save_cache("pubmed_empty", query, es)
        return []
    time.sleep(0.4)
    esum_url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?"
        f"db=pubmed&id={','.join(ids)}&retmode=json"
    )
    sm = fetch_json(esum_url)
    cache_path = save_cache("pubmed", query, sm)
    results = []
    for pid in ids:
        item = sm.get("result", {}).get(pid, {})
        authors = [a.get("name") for a in (item.get("authors") or []) if a.get("name")]
        doi = next((aid["value"] for aid in item.get("articleids", []) if aid.get("idtype") == "doi"), "unverified")
        pmc = next((aid["value"] for aid in item.get("articleids", []) if aid.get("idtype") == "pmc"), None)
        results.append(
            {
                "source": "pubmed",
                "cache_file": str(cache_path.relative_to(ROOT_DIR)),
                "pmid": pid,
                "pmc": pmc,
                "title": item.get("title") or "unverified",
                "authors": authors or ["unverified"],
                "year": (item.get("pubdate") or "unverified")[:4],
                "doi": doi,
                "url": f"https://pubmed.ncbi.nlm.nih.gov/{pid}/",
                "has_abstract": None,
            }
        )
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch and cache academic literature metadata")
    parser.add_argument("--source", choices=["openalex", "crossref", "pubmed"], required=True)
    parser.add_argument("--query", required=False)
    parser.add_argument("--doi", required=False, help="Direct DOI lookup (supported for openalex)")
    parser.add_argument("--rows", type=int, default=5)
    args = parser.parse_args()

    if args.doi and args.source == "openalex":
        out = query_openalex_doi(args.doi)
    elif not args.query:
        raise SystemExit("Either --query or (--doi with --source openalex) is required.")
    elif args.source == "openalex":
        out = query_openalex(args.query, args.rows)
    elif args.source == "crossref":
        out = query_crossref(args.query, args.rows)
    else:
        out = query_pubmed(args.query, args.rows)

    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
