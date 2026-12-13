# SPDX-FileCopyrightText: 2026 RWTH Aachen University, Institute for Man-Machine Interaction (MMI)
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Runs the competency questions of DEDL-O over the case-study descriptions.

Usage:
    python run_cqs.py                 # all queries in <dedl>/requirements/cq/
    python run_cqs.py cq01 cq10       # selected queries
    python run_cqs.py --show cq10     # print the answers, not only the counts
    python run_cqs.py --dedl PATH     # dedl checkout elsewhere (default: ../dedl)

Each query runs over dedl.ttl together with one description, so that the
queries can follow rdfs:subClassOf. For every CQ and case study the answer is
written to cq_results/<case>/<cq>.csv, and cq_results/summary.md records the
number of result rows and whether the question was answered (at least one row).

Requires rdflib.
"""
import argparse
import csv
import sys
from pathlib import Path

from rdflib import Graph, URIRef

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "cq_results"
CASES = {
    "S3I": HERE / "organizational_s3i" / "organizational_s3i_architecture.jsonld",
    "Catena-X": HERE / "catena_x" / "catena_x_architecture.jsonld",
}


def short(value) -> str:
    if value is None:
        return ""
    if isinstance(value, URIRef):
        text = str(value)
        return text.rsplit("#", 1)[-1] if "#" in text else text.rstrip("/").rsplit("/", 1)[-1]
    return str(value)


def title(query: Path) -> str:
    lines = query.read_text(encoding="utf-8").splitlines()
    return lines[1].lstrip("# ") if len(lines) > 1 else ""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("names", nargs="*", help="query names, e.g. cq01 (default: all)")
    parser.add_argument("--show", action="store_true", help="print the answers")
    parser.add_argument("--dedl", type=Path, default=HERE.parent / "dedl",
                        help="checkout of https://github.com/dedl-project/dedl (default: ../dedl)")
    args = parser.parse_args()

    queries = sorted((args.dedl / "requirements" / "cq").glob("cq*.rq"))
    if args.names:
        queries = [q for q in queries if q.stem in args.names]
    ontology = Graph().parse(args.dedl / "dedl.ttl")
    graphs = {name: Graph().parse(path, format="json-ld") + ontology for name, path in CASES.items()}

    table = {}
    for query in queries:
        text = query.read_text(encoding="utf-8")
        for case, graph in graphs.items():
            result = graph.query(text)
            rows = [[short(value) for value in row] for row in result]
            folder = RESULTS / case
            folder.mkdir(parents=True, exist_ok=True)
            with open(folder / f"{query.stem}.csv", "w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow([str(v) for v in result.vars])
                writer.writerows(rows)
            table.setdefault(query.stem, {})[case] = len(rows)
            if args.show:
                print(f"\n== {query.stem} {case}: {len(rows)} rows")
                print("  " + " | ".join(str(v) for v in result.vars))
                for row in rows:
                    print("  " + " | ".join(row))

    lines = ["# Competency questions over the case studies", "",
             "| CQ | Question | " + " | ".join(CASES) + " |", "|---|---|" + "---|" * len(CASES)]
    for query in queries:
        counts = table[query.stem]
        cells = [f"{'yes' if counts[c] else 'no'} ({counts[c]})" for c in CASES]
        lines.append(f"| {query.stem.upper().replace('CQ0', 'CQ')} | {title(query)} | " + " | ".join(cells) + " |")
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
