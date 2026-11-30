"""Local lexical retrieval only. No network, logging service, or embeddings."""
import argparse
import json
import re
from pathlib import Path

TOKENS = re.compile(r"[a-z0-9]+")
FIELDS = ("source_id", "tax_year", "entity", "form", "locator", "excerpt")


def terms(text):
    return set(TOKENS.findall(text.lower()))


def retrieve(rows, year, entity, query, limit=5):
    if type(year) is not int or not entity or not 1 <= limit <= 20:
        raise ValueError("explicit year, entity and limit 1–20 required")
    q = terms(query)
    if not q:
        raise ValueError("query needs at least one searchable token")
    ranked = []
    for row in rows:
        if row.get("tax_year") != year or row.get("entity") != entity or row.get("status") != "usable":
            continue
        if any(k not in row for k in FIELDS):
            raise ValueError("incomplete source record; review the manifest")
        score = len(q & terms(f'{row["form"]} {row["excerpt"]}'))
        if score:
            ranked.append((score, row["source_id"], row))
    return [{k: row[k] for k in FIELDS} for _, _, row in sorted(ranked, key=lambda item: (-item[0], item[1]))[:limit]]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest", type=Path)
    p.add_argument("--year", type=int, required=True)
    p.add_argument("--entity", required=True)
    p.add_argument("--query", required=True)
    p.add_argument("--limit", type=int, default=5)
    a = p.parse_args()
    print(json.dumps(retrieve(json.loads(a.manifest.read_text()), a.year, a.entity, a.query, a.limit), indent=2))
