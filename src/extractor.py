# src/extractor.py

def parse_email(raw_email):
    lines = raw_email.split("\n")

    email_data = {
        "from": None,
        "to": None,
        "date": None,
        "subject": None,
        "body": ""
    }

    body_lines = []
    body_started = False

    for line in lines:
        line_stripped = line.strip()

        if line_stripped.startswith("From:"):
            email_data["from"] = line_stripped.replace("From:", "").strip()

        elif line_stripped.startswith("To:"):
            email_data["to"] = line_stripped.replace("To:", "").strip()

        elif line_stripped.startswith("Date:"):
            email_data["date"] = line_stripped.replace("Date:", "").strip()

        elif line_stripped.startswith("Subject:"):
            email_data["subject"] = line_stripped.replace("Subject:", "").strip()

        elif line_stripped == "" and not body_started:
            body_started = True

        elif body_started:
            body_lines.append(line)

    # Fallback: if body not detected properly
    if not body_lines:
        header_keywords = ["From:", "To:", "Date:", "Subject:"]
        body_lines = [
            line for line in lines
            if not any(line.strip().startswith(k) for k in header_keywords)
        ]

    email_data["body"] = "\n".join(body_lines).strip()

    return email_data


def build_memory_objects(parsed_email, email_id):
    entities = []
    claims = []

    sender = parsed_email["from"]
    receiver = parsed_email["to"]
    date = parsed_email["date"]

    # Email entity
    email_entity = {
        "type": "Email",
        "id": f"email_{email_id}"
    }
    entities.append(email_entity)

    # Sender
    if sender:
        entities.append({
            "type": "Person",
            "id": sender
        })

        claims.append({
            "type": "SENT",
            "subject": sender,
            "object": f"email_{email_id}",
            "timestamp": date,
            "evidence": {
                "email_id": email_id,
                "excerpt": f"From: {sender}",
                "timestamp": date
            }
        })

    # Receiver
    if receiver:
        entities.append({
            "type": "Person",
            "id": receiver
        })

        claims.append({
            "type": "RECEIVED",
            "subject": receiver,
            "object": f"email_{email_id}",
            "timestamp": date,
            "evidence": {
                "email_id": email_id,
                "excerpt": f"To: {receiver}",
                "timestamp": date
            }
        })

    return entities, claims


def clean_email_body(body, max_chars=1200):
    """
    Cleans enterprise email noise:
    - Removes quoted replies (lines starting with >)
    - Removes forwarded/original message blocks
    - Removes signatures
    - Truncates long bodies
    """

    if not body:
        return ""

    lines = body.split("\n")
    cleaned_lines = []

    stop_markers = [
        "-----Original Message-----",
        "----- Forwarded",
        "From:",
        "Sent:",
        "To:",
        "Cc:"
    ]

    signature_markers = [
        "Thanks,",
        "Regards,",
        "Best,",
        "--"
    ]

    for line in lines:
        stripped = line.strip()

        # Stop at forwarded/original thread
        if any(marker in stripped for marker in stop_markers):
            break

        # Skip quoted replies
        if stripped.startswith(">"):
            continue

        # Stop at signature
        if any(stripped.startswith(marker) for marker in signature_markers):
            break

        cleaned_lines.append(line)

    cleaned_body = "\n".join(cleaned_lines).strip()

    return cleaned_body[:max_chars]