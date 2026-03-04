# Layer10 Take-Home Assignment Writeup

## Email Memory Graph using Hybrid LLM + Symbolic Extraction

---

# 1. Problem Understanding

The goal of this assignment is to transform **unstructured email data into a structured memory system**.

Emails contain valuable information such as:

* who communicated with whom
* requests made in emails
* commitments or decisions
* factual statements
* timelines of discussions

However, email text is **unstructured**, making it difficult to analyze programmatically.

To solve this, the system converts email text into a **structured memory graph**, where information can be queried, analyzed, and visualized.

---

# 2. Approach

The solution uses a **hybrid extraction architecture** combining:

### 1. Symbolic Extraction

Deterministic parsing of email headers to capture communication structure.

### 2. LLM-based Extraction

Semantic analysis of email body text to extract meaningful claims.

This hybrid approach ensures:

* **high reliability** for structural relationships
* **semantic understanding** for complex textual information

---

# 3. System Pipeline

The full pipeline is:

```
Email Dataset
      ↓
Email Parsing
      ↓
Symbolic Extraction
      ↓
LLM Claim Extraction
      ↓
Deduplication
      ↓
Memory Graph Construction
      ↓
Query System
      ↓
Visualization
```

Each stage contributes to converting raw text into **structured knowledge**.

---

# 4. Email Parsing

Raw emails are parsed to extract:

* sender
* recipient
* timestamp
* message body

These fields provide the **structural foundation** for graph construction.

Example extracted fields:

```
From: Sara Shackleton
To: William Bradford
Date: 2000-08-28
Body: I'd appreciate an update.
```

---

# 5. Symbolic Extraction

Email headers are used to create deterministic relationships:

```
Person → SENT → Email
Person → RECEIVED → Email
```

These relationships capture **communication structure** in the graph.

Advantages:

* deterministic
* no hallucination risk
* high reliability

---

# 6. LLM Claim Extraction

The email body is processed using a **Large Language Model (Gemini)** to extract semantic claims.

The LLM identifies statements such as:

* factual information
* requests
* commitments
* decisions

Supported claim types:

* FACT
* REQUEST
* COMMITMENT
* DECISION
* OTHER

Example:

Email text:

```
I'd appreciate an update.
```

Extracted claim:

```
Sara Shackleton → REQUEST → Update requested on credit handling
```

Each extracted claim includes:

* subject
* claim type
* object
* evidence span
* confidence score

---

# 7. Deduplication

To maintain graph quality, multiple deduplication steps are implemented.

### Entity Deduplication

Ensures the same person does not appear multiple times with different formats.

Example:

```
John Doe
john.doe@enron.com
JOHN.DOE@ENRON.COM
```

All normalize to one entity.

### Claim Deduplication

Claims are deduplicated using:

```
(type, subject, object, timestamp)
```

### Artifact Deduplication

Duplicate emails are removed using **hash-based deduplication**.

This prevents repeated processing of identical messages.

---

# 8. Memory Graph Construction

The extracted entities and claims are stored in a graph structure.

Nodes represent:

* People
* Emails
* Claims

Edges represent relationships:

* SENT
* RECEIVED
* FACT
* REQUEST
* COMMITMENT
* DECISION

The graph is stored as:

```
outputs/memory_graph.json
```

This JSON file contains the full **structured memory representation**.

---

# 9. Query System

Once the graph is built, several retrieval functions enable structured queries.

Examples:

### Retrieve claims by type

```
get_claims_by_type(graph, "REQUEST")
```

### Retrieve claims by subject

```
get_claims_by_subject(graph, "Sara Shackleton")
```

### Search by keyword

```
get_claims_by_object_keyword(graph, "travel")
```

### Timeline generation

```
get_timeline_for_person(graph, "Sara Shackleton")
```

### Communication analysis

```
get_sent_recipients(graph, "Sara Shackleton")
```

These queries allow the system to **reason over stored email knowledge**.

---

# 10. Graph Visualization

The memory graph is visualized using:

* NetworkX
* Matplotlib

Nodes are color-coded:

* Blue → People
* Orange → Emails
* Green → Extracted claims

This visualization helps reveal:

* communication structure
* extracted semantic relationships
* graph connectivity

---

# 11. Scalability Considerations

Processing large email datasets requires careful resource management.

The system includes several scalability mechanisms.

### LLM Call Limiting

```
MAX_EMAILS
MAX_LLM_CALLS
```

These parameters limit expensive LLM usage.

### LLM Caching

LLM outputs are stored in:

```
outputs/llm_cache.json
```

This prevents repeated API calls.

### Deduplication

Artifact deduplication avoids redundant processing of duplicate emails.

These design choices ensure the system can scale to **large datasets efficiently**.

---

# 12. Limitations

While effective, the system has several limitations.

### LLM Dependency

Semantic extraction depends on the quality of LLM responses.

### Limited Dataset Size

Due to API limits, only a subset of emails is processed in testing.

### Claim Granularity

Some claims may be overly summarized depending on the LLM output.

---

# 13. Potential Improvements

Future enhancements could include:

### Graph Database Integration

Using Neo4j or similar systems for large-scale graph storage.

### Advanced Temporal Analysis

Tracking topic evolution over time.

### Topic Clustering

Grouping related claims into discussion threads.

### Interactive UI

Building a dashboard for interactive graph exploration.

---

# 14. Conclusion

This project demonstrates how **unstructured communication data can be transformed into structured knowledge**.

The hybrid system effectively combines:

* symbolic parsing
* LLM-based semantic understanding
* graph-based memory representation

The resulting memory graph enables **structured queries, analysis, and visualization of email communication**.

This approach can be extended to many domains involving **large-scale textual communication datasets**.
