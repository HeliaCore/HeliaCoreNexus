# Use Case: Enterprise Knowledge Assistant

Deploy an AI-powered knowledge assistant that provides accurate answers from your
enterprise knowledge base using advanced retrieval-augmented generation (RAG).

## Scenario

An employee asks: "What is the MOQ for M8 DIN 931 hex bolts and what was our last
quote to Mueller GmbH?"

A single question that spans two knowledge domains (product specs + customer history).
Traditional keyword search fails. The Enterprise RAG handles it seamlessly.

## How It Works

```
Employee question
  │
  ▼
Query Analysis & Classification
  │  Type: factual + comparative
  │  Domains: product-specs, customer-history
  │  Complexity: moderate
  ▼
Hybrid Retrieval (3 modes in parallel)
  │
  ├── Semantic Search (Vector)
  │   "M8 DIN 931 specifications" → matches product docs by meaning
  │
  ├── Keyword Search (Full-Text)
  │   "MOQ" + "M8" + "DIN 931" → exact term matches in catalog
  │
  └── Knowledge Graph
      Mueller GmbH → ordered → M8 DIN 931 → last quote → price
  │
  ▼
Result Fusion (RRF)
  │  Merges results from all 3 sources
  │  Removes duplicates
  │  Re-ranks by relevance
  ▼
Answer Generation
  │  Grounded in retrieved evidence
  │  Citations linked to source documents
  ▼
Quality Evaluation
  │  Checks: accuracy, completeness, faithfulness
  │  Score: 4.5/5.0
  ▼
Employee receives answer with source citations
```

## API Usage

### 1. Semantic Search

Find documents by meaning, not just keywords:

```bash
POST /v1/knowledge/search
```

```json
{
  "query": "What fastener products comply with German DIN standards?",
  "top_k": 10,
  "namespace": "products",
  "include_score": true
}
```

**Response:**

```json
{
  "results": [
    {
      "entry": {
        "key": "product-m8-din931",
        "value": "M8×1.25 Hex Bolt DIN 931 — Grade 8.8 carbon steel...",
        "category": "product-spec",
        "tags": ["fastener", "din931", "m8"]
      },
      "score": 0.94,
      "source": "products"
    },
    {
      "entry": {
        "key": "product-m10-din933",
        "value": "M10×1.5 Hex Bolt DIN 933 — Full thread...",
        "tags": ["fastener", "din933", "m10"]
      },
      "score": 0.87
    }
  ]
}
```

### 2. Knowledge Graph Query

Traverse entity relationships:

```bash
GET /v1/knowledge/graph/query?subject=Mueller%20GmbH&max_hops=2
```

**Response:**

```json
{
  "paths": [
    {
      "nodes": ["Mueller GmbH", "M8 DIN 931 Hex Bolt", "Quote-2026-0108"],
      "edges": ["ordered", "quoted_in"],
      "properties": {
        "Quote-2026-0108": {
          "amount": "EUR 4,250",
          "date": "2026-01-08",
          "status": "accepted"
        }
      }
    }
  ]
}
```

### 3. Build Knowledge Graph

Add entity relationships from your data:

```bash
POST /v1/knowledge/graph/add
```

```json
{
  "triples": [
    {
      "subject": "Mueller GmbH",
      "predicate": "ordered",
      "object": "M8 DIN 931 Hex Bolt",
      "metadata": {"date": "2026-01-08", "quantity": 5000}
    },
    {
      "subject": "M8 DIN 931 Hex Bolt",
      "predicate": "manufactured_by",
      "object": "Factory A",
      "metadata": {"lead_time_days": 14}
    },
    {
      "subject": "Mueller GmbH",
      "predicate": "located_in",
      "object": "Germany"
    }
  ]
}
```

### 4. Text Embeddings

Generate embeddings for custom indexing:

```bash
POST /v1/knowledge/embed
```

```json
{
  "texts": [
    "M8 hex bolt specifications and pricing",
    "German DIN standard compliance requirements"
  ]
}
```

### 5. Quality Evaluation

Evaluate the quality of RAG-generated answers:

```bash
POST /v1/knowledge/evaluate
```

```json
{
  "entry_id": "product-m8-din931",
  "questions": [
    "What is the MOQ for M8 DIN 931?",
    "What material grade is available?"
  ]
}
```

**Response:**

```json
{
  "faithfulness": 0.95,
  "answer_relevancy": 0.92,
  "answer_similarity": 0.88,
  "latency_ms": 1250
}
```

## Retrieval Modes

Choose the right mode for your query:

| Mode | Best For | Speed | Accuracy |
|------|----------|-------|----------|
| `vector` | Concept-based, semantic queries | Fast | High for meaning |
| `fts` | Exact terms, product codes, names | Very fast | High for keywords |
| `hybrid` | General purpose (recommended) | Medium | Highest |
| `hybrid_3` | Complex queries needing relationships | Slower | Highest + context |

### Hybrid Search combines multiple signals:

```
Vector Search (semantic similarity)    weight: 0.5
  +
Full-Text Search (keyword matching)   weight: 0.3
  +
Knowledge Graph (relationships)        weight: 0.2
  ──────────────────────────────────
  = Reciprocal Rank Fusion (RRF)
  = Final ranked results
```

## Document Ingestion

### Supported Formats

| Format | Features |
|--------|----------|
| PDF | OCR, table extraction, figure detection |
| DOCX/DOC | Full text with formatting preservation |
| TXT/MD | Direct text indexing |
| Images (PNG/JPG) | OCR text extraction, visual description |
| Excel | Structured data extraction via OCR |

### Upload and Index

```bash
# Upload document
curl -X POST http://localhost:8080/v1/files/knowledge \
  -F "file=@product_catalog.pdf" \
  -F "category=product-catalog"

# The platform automatically:
# 1. Extracts text (OCR for scanned documents)
# 2. Identifies elements (paragraphs, tables, figures)
# 3. Generates embeddings
# 4. Extracts entities for knowledge graph
# 5. Indexes for both semantic and keyword search
```

## Key Features

| Feature | Description |
|---------|-------------|
| **Hybrid Search** | Vector + keyword + graph for comprehensive retrieval |
| **Knowledge Graph** | Entity relationships enable multi-hop reasoning |
| **Quality Evaluation** | Built-in answer quality scoring |
| **Multimodal** | Text, tables, figures, and images |
| **Embedding Cache** | Frequently queried content served instantly |
| **Citation Tracking** | Every answer links back to source documents |
