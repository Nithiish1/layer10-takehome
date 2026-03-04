# src/main.py

import pandas as pd
import json
import hashlib
from collections import Counter

from src.extractor import parse_email, build_memory_objects, clean_email_body
from src.deduplicator import deduplicate_entities, deduplicate_claims
from src.graph_builder import build_graph
from src.llm_extractor import extract_claims_with_llm
from src.cache import load_cache, save_cache, get_cached_result, store_cached_result
from src.retrieval import (
    get_claims_by_type,
    get_claims_by_subject,
    get_claims_by_object_keyword,
    get_timeline_for_person,
    get_sent_recipients,
    answer_question
)
from src.visualization import visualize_graph


def main():

    print("Loading dataset...")
    df = pd.read_csv("data/raw_corpus/emails.csv")

    MAX_EMAILS = 1  # safe for Gemini quota
    cache = load_cache()

    all_entities = []
    all_claims = []

    # Artifact dedup storage
    seen_email_hashes = set()

    # Random sample for reproducibility
    data = df.sample(n=MAX_EMAILS, random_state=42)

    for i, row in data.iterrows():

        raw_email = row["message"]
        parsed = parse_email(raw_email)

        # --------------------------------------------------
        # Artifact Deduplication
        # --------------------------------------------------
        body = parsed["body"]
        email_hash = hashlib.md5(body.encode()).hexdigest()

        if email_hash in seen_email_hashes:
            continue

        seen_email_hashes.add(email_hash)

        # --------------------------------------------------
        # Header-based extraction
        # --------------------------------------------------
        entities, claims = build_memory_objects(parsed, email_id=i)

        all_entities.extend(entities)
        all_claims.extend(claims)

        # --------------------------------------------------
        # LLM extraction with caching
        # --------------------------------------------------
        cached = get_cached_result(cache, i)

        if cached is not None:
            llm_output = cached

        else:
            clean_body = clean_email_body(parsed["body"])

            llm_output = extract_claims_with_llm(
                clean_body,
                parsed["from"]
            )

            store_cached_result(cache, i, llm_output)

            print("LLM claims for email", i, ":", llm_output["claims"])

        # --------------------------------------------------
        # Convert LLM claims to graph claims
        # --------------------------------------------------
        for claim in llm_output["claims"]:

            graph_claim = {
                "type": claim["type"],
                "subject": claim["subject"],
                "object": claim["object"],
                "timestamp": parsed["date"],
                "evidence": {
                    "email_id": i,
                    "excerpt": claim["evidence_span"],
                    "timestamp": parsed["date"],
                    "confidence": claim["confidence"]
                }
            }

            all_claims.append(graph_claim)

    # --------------------------------------------------
    # Save LLM cache
    # --------------------------------------------------
    save_cache(cache)

    # --------------------------------------------------
    # Deduplicate graph elements
    # --------------------------------------------------
    unique_entities = deduplicate_entities(all_entities)
    unique_claims = deduplicate_claims(all_claims)

    memory_graph = build_graph(unique_entities, unique_claims)

    # --------------------------------------------------
    # Graph summary
    # --------------------------------------------------
    print("\nGraph Summary:")
    print("Total Entities:", len(memory_graph["entities"]))
    print("Total Claims:", len(memory_graph["claims"]))

    # --------------------------------------------------
    # Claim analytics
    # --------------------------------------------------
    claim_types = [c["type"] for c in memory_graph["claims"]]
    distribution = Counter(claim_types)

    print("\nClaim Distribution:")
    for claim_type, count in distribution.items():
        print(f"{claim_type}: {count}")

    # -------------------------------
    # Top subjects in graph
    # -------------------------------
    subjects = [c["subject"] for c in memory_graph["claims"]]
    top_subjects = Counter(subjects).most_common(5)

    print("\nTop Subjects:")
    for subject, count in top_subjects:
        print(f"{subject}: {count}")

    # --------------------------------------------------
    # Save memory graph
    # --------------------------------------------------
    with open("outputs/memory_graph.json", "w") as f:
        json.dump(memory_graph, f, indent=4)

    print("\nGraph saved to outputs/memory_graph.json")

    # --------------------------------------------------
    # Example retrieval queries
    # --------------------------------------------------

    print("\nAll REQUESTS:")
    for c in get_claims_by_type(memory_graph, "REQUEST"):
        print("-", c["object"])

    print("\nTravel-related claims:")
    for c in get_claims_by_object_keyword(memory_graph, "travel"):
        print("-", c["object"])

    # --------------------------------------------------
    # Timeline example
    # --------------------------------------------------

    print("\nTimeline for phillip.allen@enron.com")

    timeline = get_timeline_for_person(
        memory_graph,
        "phillip.allen@enron.com"
    )

    for event in timeline[:5]:
        print(event["timestamp"], "-", event["object"])

    # --------------------------------------------------
    # Question answering demo
    # --------------------------------------------------

    print("\nQuestion Answering Demo")

    response = answer_question(
        memory_graph,
        "show travel facts"
    )

    print("\nAnswer:")
    print(response["answer"])

    print("\nEvidence:")
    for e in response["evidence"]:
        print("-", e["object"], "|", e.get("timestamp"))

    # --------------------------------------------------
    # Graph visualization
    # --------------------------------------------------
    memory_graph["claims"] = memory_graph["claims"][:15]

    print("\nOpening graph visualization...")

    visualize_graph(memory_graph)


if __name__ == "__main__": 
    main()