# Knowledge Engine API

Enterprise knowledge search, semantic retrieval, and knowledge graph management.

## Semantic Search

```
POST /v1/knowledge/search
```

Search your enterprise knowledge base using natural language queries.

**Request:**

```json
{
  "query": "What is the MOQ for M8 DIN 931 hex bolts?",
  "top_k": 5,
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
        "value": "M8×1.25 Hex Bolt DIN 931, MOQ: 1000 pcs, Lead time: 14 days...",
        "category": "product-spec",
        "tags": ["fastener", "din931", "m8"]
      },
      "score": 0.94,
      "source": "products"
    }
  ]
}
```

## Text Embeddings

```
POST /v1/knowledge/embed
```

Generate embeddings for text inputs:

```json
{
  "texts": ["M8 hex bolt specifications", "DIN 931 standard requirements"]
}
```

**Response:**

```json
{
  "embeddings": [[0.012, -0.045, ...], [0.031, -0.012, ...]],
  "model": "bge-m3",
  "dimension": 1024,
  "cached": [false, true]
}
```

## Knowledge Graph

### Add Relationships

```
POST /v1/knowledge/graph/add
```

```json
{
  "triples": [
    {
      "subject": "Mueller GmbH",
      "predicate": "ordered",
      "object": "M8 DIN 931 Hex Bolt"
    },
    {
      "subject": "M8 DIN 931 Hex Bolt",
      "predicate": "manufactured_by",
      "object": "Factory A"
    }
  ]
}
```

### Query Graph

```
GET /v1/knowledge/graph/query?subject=Mueller%20GmbH&max_hops=2
```

Returns all connected entities within 2 hops.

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
    "procedures": 7120
  },
  "embeddings_cached": 12350,
  "graph_triples": 8900
}
```

## Features

- **Hybrid search**: Combines semantic (vector) and keyword (full-text) search
- **Result fusion**: Reciprocal Rank Fusion merges results from both search modes
- **LLM re-ranking**: Language model re-ranks results for business relevance
- **Embedding cache**: Frequently queried texts are cached for fast retrieval
- **Knowledge graph**: Entity relationships for contextual understanding
