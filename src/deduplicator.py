# src/deduplicator.py

import re


def normalize_email(email):
    if not email:
        return None

    email = email.strip().lower()

    match = re.search(r"<(.+?)>", email)
    if match:
        email = match.group(1)

    return email


def deduplicate_entities(entities):
    unique = {}

    for entity in entities:
        entity_type = entity["type"]
        entity_id = entity["id"]

        if entity_type == "Person":
            entity_id = normalize_email(entity_id)

        key = (entity_type, entity_id)

        unique[key] = {
            "type": entity_type,
            "id": entity_id
        }

    return list(unique.values())


def deduplicate_claims(claims):

    merged = {}

    for claim in claims:

        key = (
            claim.get("type"),
            claim.get("subject"),
            claim.get("object")
        )

        if key not in merged:

            merged[key] = {
                "type": claim.get("type"),
                "subject": claim.get("subject"),
                "object": claim.get("object"),
                "timestamp": claim.get("timestamp"),
                "evidence": [claim.get("evidence")]
            }

        else:
            # merge evidence instead of overwriting
            merged[key]["evidence"].append(claim.get("evidence"))

    return list(merged.values())