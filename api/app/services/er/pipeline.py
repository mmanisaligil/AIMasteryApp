import csv
from dataclasses import dataclass
from typing import Dict, List, Tuple
from rapidfuzz import fuzz


@dataclass
class Entity:
    entity_id: str
    name: str
    entity_type: str
    city: str | None
    country: str | None
    email_domain: str | None


PROFILES = {
    "crm_dedup": {
        "auto_threshold": 0.82,
        "review_threshold": 0.62,
        "weights": {"name": 0.6, "identifier": 0.3, "address": 0.1},
        "allowed_fields": ["name", "email_domain", "city", "country"],
    },
    "compliance_strict": {
        "auto_threshold": 0.9,
        "review_threshold": 0.75,
        "weights": {"name": 0.5, "identifier": 0.4, "address": 0.1},
        "allowed_fields": ["name", "email_domain", "city", "country"],
    },
    "lead_enrichment": {
        "auto_threshold": 0.78,
        "review_threshold": 0.58,
        "weights": {"name": 0.55, "identifier": 0.25, "address": 0.2},
        "allowed_fields": ["name", "email_domain", "city", "country"],
    },
}


def normalize(value: str) -> str:
    return "".join(ch.lower() if ch.isalnum() or ch.isspace() else " " for ch in value).strip()


def tokenize(value: str) -> List[str]:
    return [token for token in normalize(value).split() if token]


def blocking_keys(name: str, email_domain: str | None) -> List[str]:
    tokens = tokenize(name)
    keys = []
    if tokens:
        keys.append(tokens[0][:3])
        keys.append(tokens[-1][:3])
    if email_domain:
        keys.append(email_domain.split(".")[0])
    return list({key for key in keys if key})


def jaccard(tokens_a: List[str], tokens_b: List[str]) -> float:
    set_a, set_b = set(tokens_a), set(tokens_b)
    if not set_a or not set_b:
        return 0.0
    return len(set_a & set_b) / len(set_a | set_b)


def parse_csv(csv_text: str) -> List[Dict[str, str]]:
    reader = csv.DictReader(csv_text.splitlines())
    return [row for row in reader if row.get("name")]


def score_entity(row: Dict[str, str], candidate: Entity, profile: dict) -> Tuple[float, dict]:
    name_score = fuzz.token_sort_ratio(row["name"], candidate.name) / 100.0
    row_tokens = tokenize(row["name"])
    cand_tokens = tokenize(candidate.name)
    token_jaccard = jaccard(row_tokens, cand_tokens)

    email_domain = row.get("email_domain")
    identifier_score = 1.0 if email_domain and candidate.email_domain and email_domain == candidate.email_domain else 0.0
    address_score = 1.0 if row.get("city") and candidate.city and row.get("city").lower() == candidate.city.lower() else 0.0

    weights = profile["weights"]
    final_score = (
        name_score * weights["name"]
        + identifier_score * weights["identifier"]
        + address_score * weights["address"]
    )

    positive_signals = []
    negative_signals = []
    missing_signals = []

    if name_score > 0.8:
        positive_signals.append("Benzer isim")
    else:
        negative_signals.append("İsim benzerliği düşük")

    if email_domain:
        if identifier_score == 1.0:
            positive_signals.append("Email domain eşleşti")
        else:
            negative_signals.append("Email domain eşleşmedi")
    else:
        missing_signals.append("Email domain eksik")

    if row.get("city"):
        if address_score == 1.0:
            positive_signals.append("Şehir eşleşti")
        else:
            negative_signals.append("Şehir eşleşmedi")
    else:
        missing_signals.append("Şehir eksik")

    rationale = {
        "name_score": round(name_score, 3),
        "token_jaccard": round(token_jaccard, 3),
        "positive_signals": positive_signals,
        "negative_signals": negative_signals,
        "missing_signals": missing_signals,
    }

    return final_score, rationale


def run_pipeline(
    csv_text: str,
    entities: List[Entity],
    use_case: str,
) -> Tuple[List[dict], List[dict]]:
    profile = PROFILES.get(use_case, PROFILES["crm_dedup"])
    rows = parse_csv(csv_text)

    blocks: Dict[str, List[Entity]] = {}
    for entity in entities:
        for key in blocking_keys(entity.name, entity.email_domain):
            blocks.setdefault(key, []).append(entity)

    audit = []
    audit.append({"step": "normalization", "payload": {"rows": len(rows)}})

    results = []
    for row in rows:
        keys = blocking_keys(row.get("name", ""), row.get("email_domain"))
        candidates = []
        for key in keys:
            candidates.extend(blocks.get(key, []))
        candidates = list({c.entity_id: c for c in candidates}.values())

        audit.append({"step": "candidate_generation", "payload": {"row": row, "count": len(candidates)}})

        scored = []
        for candidate in candidates:
            score, rationale = score_entity(row, candidate, profile)
            scored.append((candidate, score, rationale))

        scored.sort(key=lambda item: item[1], reverse=True)
        top = scored[0] if scored else None
        second = scored[1] if len(scored) > 1 else None

        status = "UNRESOLVED"
        review_payload = None
        if top:
            ambiguity = second is not None and abs(top[1] - second[1]) < 0.05
            if top[1] >= profile["auto_threshold"] and not ambiguity:
                status = "MATCHED"
            elif top[1] >= profile["review_threshold"]:
                status = "NEEDS_REVIEW"
                review_payload = {
                    "top_candidates": [
                        {
                            "entity_id": top[0].entity_id,
                            "name": top[0].name,
                            "score": round(top[1], 3),
                            "rationale": top[2],
                        }
                    ],
                    "suggested_missing_signals": top[2]["missing_signals"],
                    "ambiguity": ambiguity,
                }
            else:
                status = "UNRESOLVED"

        results.append(
            {
                "input": row,
                "status": status,
                "match": {
                    "entity_id": top[0].entity_id,
                    "name": top[0].name,
                    "score": round(top[1], 3),
                    "rationale": top[2],
                }
                if top
                else None,
                "review_payload": review_payload,
            }
        )

        audit.append({"step": "scoring", "payload": {"row": row, "top_score": top[1] if top else None}})

    return results, audit
