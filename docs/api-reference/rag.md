# Enterprise RAG API

Advanced retrieval-augmented generation with hybrid search, knowledge graphs,
temporal analysis, and agentic query processing.

## Overview

The Enterprise RAG API provides intelligent document retrieval and answer generation
that goes far beyond simple keyword search:

```
                    ┌──────────────────┐
                    │   User Query     │
                    └────────┬─────────┘
                             │
                    ┌────────▼─────────┐
                    │  Query Analysis  │
                    │  & Classification│
                    └────────┬─────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
     ┌─────────────┐ ┌────────────┐ ┌───────────┐
     │   Vector    │ │  Full-Text │ │ Knowledge │
     │   Search    │ │   Search   │ │   Graph   │
     │  (semantic) │ │ (keyword)  │ │  (entity) │
     └──────┬──────┘ └─────┬──────┘ └─────┬─────┘
            │              │              │
            └──────────────┼──────────────┘
                           │
                  ┌────────▼─────────┐
                  │  Result Fusion   │
                  │  (RRF Ranking)   │
                  └────────┬─────────┘
                           │
                  ┌────────▼─────────┐
                  │  LLM Re-Ranking  │
                  └────────┬─────────┘
                           │
                  ┌────────▼─────────┐
                  │ Answer Generation│
                  │  (with citations)│
                  └────────┬─────────┘
                           │
                  ┌────────▼─────────┐
                  │ Quality Check    │
                  └──────────────────┘
```

## Unified Query

The primary endpoint for all RAG queries with automatic mode selection.

```
POST /v1/rag/query
```

**Request:**

```json
{
  "query": "What was our total revenue from German customers in Q1?",
  "mode": "auto",
  "collection": "sales-data",
  "top_k": 10,
  "include_sources": true,
  "options": {
    "rerank": true,
    "use_graph": true,
    "max_hops": 2
  }
}
```

**Query Modes:**

| Mode | Description | Use When |
|------|-------------|----------|
| `auto` | Automatic mode selection based on query | Default, recommended |
| `rag` | Full RAG pipeline with retrieval | Factual questions about your data |
| `chat` | Direct LLM conversation (no retrieval) | General questions, brainstorming |
| `vision` | Visual content processing | Questions about images/diagrams |
| `temporal` | Time-series and timeline queries | Trend analysis, event tracking |

**Response:**

```json
{
  "success": true,
  "answer": "Total revenue from German customers in Q1 2026 was EUR 2.3M, a 12% increase from Q4 2025. Top accounts: Mueller GmbH (EUR 450K), Schmidt AG (EUR 380K)...",
  "sources": [
    {
      "id": "doc-q1-report-p12",
      "content": "Germany segment revenue: EUR 2,312,450...",
      "score": 0.96,
      "source": "Q1_2026_Sales_Report.pdf",
      "page": 12,
      "retrieval_method": "hybrid"
    }
  ],
  "route_path": "rag",
  "confidence": 0.92,
  "latency_ms": 1450
}
```

---

## Retrieval Endpoints

### Semantic Search (Vector)

```
POST /v1/knowledge/search
```

Find documents by meaning using embedding similarity:

```json
{
  "query": "environmental sustainability initiatives",
  "top_k": 10,
  "namespace": "csr-reports",
  "include_score": true,
  "filters": {
    "category": "sustainability",
    "tags": ["2026"]
  }
}
```

### Full-Text Search

```
POST /v1/rag/search/fts
```

Precise keyword matching with tokenization:

```json
{
  "query": "DIN 931 M8 specifications",
  "top_k": 20,
  "collection": "product-catalog"
}
```

### Hybrid Search (Recommended)

```
POST /v1/rag/search/hybrid
```

Combines vector + full-text + knowledge graph:

```json
{
  "query": "What products did Mueller GmbH order last quarter?",
  "mode": "hybrid_3",
  "top_k": 10,
  "collection": "sales-data",
  "enable_kg_expand": true,
  "max_hops": 2
}
```

**Response includes fusion statistics:**

```json
{
  "results": [...],
  "statistics": {
    "vector_results": 8,
    "fts_results": 5,
    "kg_expanded": 3,
    "duplicates_removed": 2,
    "final_count": 10
  }
}
```

### Deep Multimodal Retrieval

```
POST /v1/rag/search/deep
```

Advanced retrieval with knowledge graph expansion and visual asset association:

```json
{
  "query": "carbon emission reduction targets",
  "evidence_ids": ["eid-123", "eid-456"],
  "top_k": 5,
  "enable_visual": true,
  "collection": "csr-reports"
}
```

---

## Knowledge Graph

### Add Entities & Relationships

```
POST /v1/knowledge/graph/add
```

```json
{
  "triples": [
    {
      "subject": "Heliacore",
      "predicate": "achieved",
      "object": "Carbon Neutral Certification",
      "metadata": {
        "date": "2026-03-01",
        "certifier": "SGS"
      }
    }
  ],
  "namespace": "sustainability"
}
```

### Query Relationships

```
GET /v1/knowledge/graph/query?subject=Heliacore&predicate=achieved&max_hops=3
```

Returns all connected entities within the specified hop distance.

### Entity Types

The knowledge graph supports any entity type. Common patterns:

| Domain | Entity Types | Relationship Examples |
|--------|-------------|----------------------|
| Sales | Customer, Product, Order, Quote | ordered, quoted, purchased |
| HR | Employee, Department, Project | works_in, manages, assigned_to |
| Supply Chain | Supplier, Material, Factory | supplies, manufactures, ships_to |
| Compliance | Regulation, Certification, Audit | complies_with, certified_by |

---

## Temporal RAG

### Timeline Query

Query time-series data for entities:

```
POST /v1/rag/temporal
```

```json
{
  "entity_id": "mueller-gmbh",
  "time_range": ["2025-01-01", "2026-03-31"],
  "query": "How has order volume changed?",
  "include_timeline": true,
  "max_events": 50
}
```

**Response:**

```json
{
  "entity_id": "mueller-gmbh",
  "timeline": [
    {
      "timestamp": "2025-01-15T00:00:00",
      "event": "First inquiry received",
      "type": "inquiry",
      "metadata": {"product": "M8 DIN 931", "quantity": 2000}
    },
    {
      "timestamp": "2025-03-22T00:00:00",
      "event": "First order placed",
      "type": "order",
      "metadata": {"amount": "EUR 3,200", "quantity": 5000}
    },
    {
      "timestamp": "2025-09-10T00:00:00",
      "event": "Repeat order — volume doubled",
      "type": "order",
      "metadata": {"amount": "EUR 6,800", "quantity": 10000}
    },
    {
      "timestamp": "2026-02-05T00:00:00",
      "event": "Strategic partnership discussion",
      "type": "meeting",
      "metadata": {"topic": "Annual supply agreement"}
    }
  ],
  "answer": "Mueller GmbH's order volume has grown 5x over 14 months, from an initial 2,000-piece inquiry to 10,000-piece repeat orders. They are now in discussions for an annual supply agreement.",
  "event_count": 4
}
```

### Story Generation

Generate narrative summaries from temporal data:

```
POST /v1/rag/story
```

```json
{
  "entity_id": "mueller-gmbh",
  "story_type": "summary",
  "format": "markdown",
  "max_length": 1000
}
```

**Response:**

```json
{
  "story": "## Mueller GmbH — Customer Journey\n\nMueller GmbH, based in Stuttgart, Germany, began as a cold inquiry in January 2025...",
  "story_type": "summary",
  "sources_used": 8,
  "word_count": 450
}
```

**Story Types:**

| Type | Description |
|------|-------------|
| `timeline` | Chronological event progression |
| `summary` | Key facts condensed into narrative |
| `analysis` | Thematic interpretation with insights |

---

## Document Ingestion

### Upload & Auto-Index

```
POST /v1/rag/upload
Content-Type: multipart/form-data
```

```bash
curl -X POST http://localhost:8080/v1/rag/upload \
  -F "file=@annual_report.pdf" \
  -F "collection=reports" \
  -F "extract_entities=true"
```

The platform automatically:

1. **Extracts content** — OCR for scanned documents, text extraction for digital
2. **Identifies elements** — Paragraphs, tables, figures, headings, formulas
3. **Generates embeddings** — Semantic vectors for each content element
4. **Extracts entities** — People, organizations, products, dates, amounts
5. **Builds knowledge graph** — Relationships between extracted entities
6. **Indexes for search** — Both semantic (vector) and keyword (full-text)

### Supported Formats

| Format | Processing | Features |
|--------|-----------|----------|
| PDF | OCR + text extraction | Tables, figures, page-level metadata |
| DOCX/DOC | Native text extraction | Formatting preservation |
| TXT/MD | Direct indexing | Fastest processing |
| PNG/JPG | Vision-enhanced OCR | Chart/diagram understanding |
| Excel | Structured extraction | Row/column parsing |

### Batch Upload

```
POST /v1/rag/upload/batch
```

Upload multiple documents at once. Each receives a job ID for progress tracking.

### Job Status

```
GET /v1/rag/jobs/{job_id}
```

```json
{
  "job_id": "job-abc123",
  "filename": "annual_report.pdf",
  "status": "processing",
  "progress": 0.65,
  "pages_processed": 42,
  "total_pages": 65,
  "elements_extracted": 380,
  "entities_found": 95
}
```

---

## Collection Management

### Create Collection

```
POST /v1/rag/collections
```

```json
{
  "name": "Q1 2026 Reports",
  "description": "All Q1 2026 quarterly reports and analyses",
  "collection_type": "static",
  "visibility": "shared"
}
```

**Collection Types:**

| Type | Description |
|------|-------------|
| `static` | Standard document collection |
| `temporal` | Time-series data with timeline support |
| `interactive_story` | Narrative-capable with story generation |

### List Collections

```
GET /v1/rag/collections
```

```json
{
  "collections": [
    {
      "collection_id": "col-abc123",
      "name": "Q1 2026 Reports",
      "statistics": {
        "total_pages": 500,
        "vector_count": 5000,
        "graph_nodes": 200,
        "graph_edges": 500
      }
    }
  ]
}
```

---

## Answer Quality Evaluation

Evaluate the quality of RAG-generated answers:

```
POST /v1/rag/evaluate
```

```json
{
  "query": "What is our carbon reduction target?",
  "answer": "The company targets 40% carbon reduction by 2030...",
  "context": ["Source chunk 1...", "Source chunk 2..."],
  "metrics": ["accuracy", "completeness", "relevance", "faithfulness"]
}
```

**Response:**

```json
{
  "overall_score": 4.5,
  "criterion_scores": [
    {"criterion": "accuracy", "score": 4.8, "reasoning": "Answer matches source data precisely"},
    {"criterion": "completeness", "score": 4.2, "reasoning": "Missing interim targets for 2027"},
    {"criterion": "relevance", "score": 4.8, "reasoning": "Directly answers the question"},
    {"criterion": "faithfulness", "score": 4.2, "reasoning": "All claims traceable to sources"}
  ],
  "passed": true,
  "suggestions": ["Consider adding interim milestone targets"]
}
```

---

## Statistics

```
GET /v1/knowledge/stats
```

```json
{
  "total_entries": 15420,
  "by_namespace": {
    "products": 5200,
    "customers": 3100,
    "reports": 7120
  },
  "embeddings_cached": 12350,
  "graph_triples": 8900,
  "search_queries_today": 450,
  "avg_search_latency_ms": 180
}
```
