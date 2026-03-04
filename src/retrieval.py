# src/retrieval.py


def get_claims_by_type(graph, claim_type):
    return [c for c in graph["claims"] if c["type"] == claim_type]


def get_claims_by_subject(graph, subject):
    return [c for c in graph["claims"] if c["subject"] == subject]


def get_claims_by_object_keyword(graph, keyword):
    keyword = keyword.lower()
    return [
        c for c in graph["claims"]
        if keyword in c["object"].lower()
    ]


def get_timeline_for_person(graph, subject):
    claims = get_claims_by_subject(graph, subject)
    return sorted(claims, key=lambda x: x.get("timestamp") or "")


def get_sent_recipients(graph, sender_email):
    results = []

    for claim in graph["claims"]:
        if claim["type"] == "SENT" and claim["subject"] == sender_email:
            email_id = claim["object"]

            for c in graph["claims"]:
                if c["type"] == "RECEIVED" and c["object"] == email_id:
                    results.append({
                        "recipient": c["subject"],
                        "timestamp": c.get("timestamp"),
                        "evidence": c.get("evidence")
                    })

    return results


# -------------------------------------------------------
# NEW FUNCTION: Evidence-grounded Question Answering
# -------------------------------------------------------
def answer_question(graph, question):

    question = question.lower()
    results = []

    # Query by claim type
    if "request" in question:
        results = get_claims_by_type(graph, "REQUEST")

    elif "fact" in question:
        results = get_claims_by_type(graph, "FACT")

    # Query by keyword
    elif "travel" in question:
        results = get_claims_by_object_keyword(graph, "travel")

    # Query by specific person
    elif "phillip" in question:
        results = get_claims_by_subject(graph, "phillip.allen@enron.com")

    return {
        "answer": f"Found {len(results)} relevant claims.",
        "evidence": results[:5]
    }