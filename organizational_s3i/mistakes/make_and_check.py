# SPDX-FileCopyrightText: 2026 RWTH Aachen University, Institute for Man-Machine Interaction (MMI)
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Re-inserts mistakes made while the S³I description was developed and checks which rules report them.

Each mistake was present in an earlier version of organizational_s3i_architecture.jsonld
and was corrected later, D6 after rule R10 had found it. For each mistake, the script
copies the current description, puts exactly this mistake back in, writes the copy to
D<n>_<name>.jsonld next to this script and runs the validator of DEDL-O
(shapes/validate.py in the dedl repository) on it. results.md lists, per mistake,
the findings that the clean description does not have.

Usage:  python make_and_check.py [--dedl PATH]   (default: ../../../dedl)
Requires rdflib and pyshacl.
"""
import argparse
import copy
import importlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent / "organizational_s3i_architecture.jsonld"
shacl = None                               # dedl/shapes/validate.py, imported in main()


# --- helpers on the JSON-LD graph -------------------------------------------------
def node(graph, node_id):
    return next(n for n in graph if n.get("@id") == node_id)


def as_list(value):
    return value if isinstance(value, list) else [value]


def drop_ref(graph, node_id, prop, ref):
    n = node(graph, node_id)
    kept = [v for v in as_list(n.get(prop, [])) if v.get("@id") != ref]
    if kept:
        n[prop] = kept
    else:
        n.pop(prop, None)


def drop_node(graph, node_id):
    graph[:] = [n for n in graph if n.get("@id") != node_id]


# --- the mistakes ------------------------------------------------------------------
def d1_phantom_output(g):
    """link_hmi claims an output that the API never produces (PUT answers 201 without body)."""
    g.append({"@id": "linked_default_hmi", "@type": "BBO:DataResource",
              "schema:name": "Linked default HMI (mistake: not returned by the API)"})
    g.append({"@id": "map_link_hmi_out", "@type": "dedl:ParameterMapping",
              "dedl:source": {"@id": "prop_thing_identity_identifier"},
              "dedl:target": {"@id": "linked_default_hmi"}})
    node(g, "link_hmi")["dedl:mapsOutput"] = [{"@id": "map_link_hmi_out"}]
    node(g, "link_output")["BBO:has_resourceOutputRef"] = [{"@id": "linked_default_hmi"}]


def d2_invisible_gateway_input(g):
    """createDefaultHMI decides the second branch, but is not in the model."""
    cond = node(g, "cond_hmi_true")
    cond.pop("dedl:evaluatesDataResource")
    drop_ref(g, "signup_process_input", "BBO:has_resourceInputRef", "signup_create_default_hmi")
    drop_ref(g, "signup_process_input", "dedl:optionalInputRef", "signup_create_default_hmi")
    drop_node(g, "signup_create_default_hmi")


def d3_missing_realm(g):
    """The token URL cannot be composed: /realms/{realm} is missing, and so is the parameter."""
    node(g, "keycloak-token-endpoint")["dedl:path"] = "/protocol/openid-connect/token"
    drop_ref(g, "keycloak-token-endpoint", "dedl:httpParameter", "param_realm")
    drop_ref(g, "get_token", "dedl:mapsInput", "map_token_realm")
    drop_node(g, "map_token_realm")


def d4_json_instead_of_form(g):
    """The token request is declared as JSON; Keycloak expects it form-encoded."""
    node(g, "keycloak-token-endpoint")["hctl:forContentType"] = "application/json"


def d5_create_hmi_unwired(g):
    """create_hmi is wired in neither direction: no input and no output mappings."""
    task = node(g, "create_hmi")
    for prop in ("dedl:mapsInput", "dedl:mapsOutput"):
        for ref in as_list(task.pop(prop, [])):
            drop_node(g, ref["@id"])


def d6_missing_content_type(g):
    """Found by R10 in the finished model: two endpoints with a request body had no content type."""
    for endpoint in ("aas-config-persons-create", "aas-config-things-create"):
        node(g, endpoint).pop("hctl:forContentType")


MISTAKES = [
    # id, description, function
    ("D1", "link_hmi claims an output the API never produces", d1_phantom_output),
    ("D2", "createDefaultHMI decides a branch but is invisible", d2_invisible_gateway_input),
    ("D3", "/realms/{realm} missing in the token URL", d3_missing_realm),
    ("D4", "token request declared as JSON, not form-encoded", d4_json_instead_of_form),
    ("D5", "create_hmi unwired in both directions", d5_create_hmi_unwired),
    ("D6", "request body without content type (2 endpoints)", d6_missing_content_type),
]


# --- the checker ------------------------------------------------------------------
def shape_rules(path: Path, shapes, ontology) -> dict[str, int]:
    found = {}
    for r in shacl.check(shacl.load(path), shapes, ontology):
        key = r["rule"] + (" (Warning)" if r["severity"] == "Warning" else "")
        found[key] = found.get(key, 0) + 1
    return found


def fmt(found: dict[str, int]) -> str:
    return ", ".join(f"{k} ({v})" for k, v in sorted(found.items(), key=lambda kv: shacl.rule_key(kv[0]))) or "–"


def main() -> int:
    global shacl
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dedl", type=Path, default=HERE.parents[2] / "dedl",
                        help="checkout of https://github.com/dedl-project/dedl (default: ../../../dedl)")
    args = parser.parse_args()
    sys.path.insert(0, str(args.dedl / "shapes"))
    shacl = importlib.import_module("validate")

    source = json.loads(MODEL.read_text(encoding="utf-8"))
    shapes, ontology = shacl.load(shacl.SHAPES), shacl.load(shacl.ONTOLOGY)
    baseline = shape_rules(MODEL, shapes, ontology)
    rows = []
    for mistake_id, text, mutate in MISTAKES:
        doc = copy.deepcopy(source)
        mutate(doc["@graph"])
        slug = mutate.__name__.split("_", 1)[1]
        path = HERE / f"{mistake_id}_{slug}.jsonld"
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        found = {k: v for k, v in shape_rules(path, shapes, ontology).items() if baseline.get(k) != v}
        rows.append((mistake_id, text, fmt(found)))
        print(f"{mistake_id}: {fmt(found)}")

    lines = [
        "# Mistakes made while modeling S³I, re-inserted",
        "",
        "Generated by `make_and_check.py`. Each row is a copy of the current description with",
        "exactly one mistake put back in. Only findings that the clean description does not have",
        "are listed. The clean description has one intended R9 warning.",
        "",
        "| ID | Mistake | Findings of validate.py |",
        "|---|---|---|",
    ]
    lines += [f"| {' | '.join(r)} |" for r in rows]
    (HERE / "results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
