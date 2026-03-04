# Layer10 Take-Home Assignment

## Email Memory Graph using Hybrid LLM + Symbolic Extraction

---

# Overview

This project builds a **memory graph from email communication**.
The goal is to transform **unstructured email text into structured knowledge** that can be queried and analyzed.

The system combines:

• **Symbolic extraction** from email headers
• **LLM-based semantic extraction** from email body
• **Graph construction and querying** for structured memory

The final output is a **memory graph** representing relationships between people, emails, and extracted claims.

---

# Architecture Diagram

```
Emails → Parser → Hybrid Extraction → Memory Graph → Query System → Visualization
```

This pipeline converts **unstructured email communication into structured knowledge**.

---

# System Architecture

The pipeline follows this structure:

```
Email Dataset
      ↓
Email Parsing (headers + body)
      ↓
Symbolic Extraction
(SENT / RECEIVED relationships)
      ↓
LLM Claim Extraction
(FACT / REQUEST / COMMITMENT / DECISION)
      ↓
Deduplication
      ↓
Memory Graph Construction
      ↓
Query & Retrieval
      ↓
Graph Visualization
```

This hybrid design allows the system to combine **deterministic parsing** with **semantic reasoning**.

---

# Memory Graph Representation

Each extracted claim is represented as a **graph relationship**:

```
Subject → Relationship → Object
```

Example:

```
Sara Shackleton → REQUEST → Update requested on credit handling
Phillip Allen → FACT → Traveling reduces enjoyment of business trips
```

Each claim contains structured metadata:

```
{
  "type": "REQUEST",
  "subject": "Sara Shackleton",
  "object": "Update requested on credit handling",
  "timestamp": "2000-08-28",
  "evidence": {
      "excerpt": "I'd appreciate an update.",
      "confidence": 0.95
  }
}
```

This ensures:

• traceability to the original email
• grounded evidence
• confidence scoring

---

# Features

## 1. Email Parsing

The system parses raw email text to extract:

• sender
• recipients
• timestamp
• message body

These provide the **structural backbone** of the graph.

---

## 2. Hybrid Information Extraction

Two complementary extraction methods are used.

### Symbolic Extraction

Extracted from email headers:

```
Person → SENT → Email
Person → RECEIVED → Email
```

This captures **communication relationships**.

### LLM Claim Extraction

Email body text is analyzed using an LLM to extract semantic claims.

Supported claim types:

• FACT
• REQUEST
• COMMITMENT
• DECISION
• OTHER

This allows the system to capture **meaningful actions and statements** from email text.

---

## 3. Deduplication

To ensure clean graph construction the system removes:

• duplicate entities
• duplicate claims
• duplicate email artifacts

This prevents repeated nodes and redundant relationships.

---

## 4. Memory Graph Construction

The extracted information is stored in a graph structure.

Nodes represent:

• People
• Emails
• Claims

Edges represent relationships:

• SENT
• RECEIVED
• FACT
• REQUEST
• COMMITMENT

The resulting graph is saved to:

```
outputs/memory_graph.json
```

---

## 5. Query System

The system supports several retrieval functions.

Examples include:

• Retrieve all claims of a specific type
• Retrieve claims made by a person
• Search claims by keyword
• Generate a timeline for a person
• Identify email recipients

Example queries:

```
All REQUESTS
Travel-related claims
Timeline for Sara Shackleton
Who emailed whom
```

These queries demonstrate **reasoning over structured email memory**.

---

## 6. Graph Visualization

The system visualizes the memory graph using **NetworkX and Matplotlib**.

Nodes represent:

• People (blue)
• Emails (orange)
• Extracted claims (green)

Edges represent relationships between them.

### Example Visualization

![Memory Graph Visualization](assets/Figure_1.png)

This visualization helps understand the **structure of extracted knowledge**.

---

# Project Structure

```
layer10/
│
├─ assets/
│   └─ Figure_1.png
│
├─ data/
│   └─ raw_corpus/
│        └─ emails.csv
│
├─ outputs/
│   ├─ memory_graph.json
│   ├─ example_queries.json
│   └─ llm_cache.json
│
├─ src/
│   ├─ extractor.py
│   ├─ llm_extractor.py
│   ├─ graph_builder.py
│   ├─ retrieval.py
│   ├─ deduplicator.py
│   ├─ cache.py
│   ├─ visualization.py
│   └─ main.py
│
├─ .env
├─ .gitignore
├─ requirements.txt
├─ README.md
└─ writeup.md
```

---

# Installation

Install dependencies using:

```
pip install -r requirements.txt
```

---

# Environment Setup

Create a `.env` file in the project root:

```
GEMINI_API_KEY=your_api_key_here
```

This key is used for **LLM claim extraction**.

---

# Running the Project

Run the full pipeline with:

```
python -m src.main
```

The system will:

1. Load the email dataset
2. Extract structured claims
3. Build the memory graph
4. Save the graph to `outputs/memory_graph.json`
5. Run example queries
6. Display the graph visualization

---

# Example Output

Example console output:

```
Loading dataset...

Graph Summary:
Total Entities: 30
Total Claims: 45

Claim Distribution:
FACT: 14
REQUEST: 5
COMMITMENT: 2
OTHER: 3
```

Example queries:

```
All REQUESTS:
- Update requested on credit handling
- Contact Paul Radous regarding credit derivatives

Travel-related claims:
- Business travel reduces enjoyment
```

---

# Scalability Considerations

To control LLM cost and processing time the system includes:

• **MAX_EMAILS limit** to restrict processing size
• **LLM caching** to avoid repeated API calls
• **artifact deduplication** to skip duplicate emails

These mechanisms allow the system to scale to larger datasets.

---

# Technologies Used

Python
Pandas
NetworkX
Matplotlib
Google Gemini API
dotenv

---

# Author

**Nithiish**
IIT Kharagpur

Dual Degree
Metallurgical & Materials Engineering + Financial Engineering
