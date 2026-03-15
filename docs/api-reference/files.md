# Files API

Upload, manage, and share files across agents and workflows.

## Upload File

```
POST /v1/files/{namespace}
Content-Type: multipart/form-data
```

**Form Fields:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `file` | file | Yes | The file to upload |
| `category` | string | No | File category for organization |
| `tags` | string | No | Comma-separated tags |
| `description` | string | No | Human-readable description |
| `created_by` | string | No | Uploader identity |

**Example:**

```bash
curl -X POST http://localhost:8080/v1/files/reports \
  -F "file=@Q1_analysis.pdf" \
  -F "category=quarterly-report" \
  -F "tags=q1,2026,analysis" \
  -F "description=Q1 2026 sales analysis report"
```

**Response (201):**

```json
{
  "file_id": "f8a2c3d1-...",
  "namespace": "reports",
  "filename": "Q1_analysis.pdf",
  "content_type": "application/pdf",
  "size_bytes": 245120,
  "category": "quarterly-report",
  "tags": ["q1", "2026", "analysis"],
  "checksum": "sha256:abc123...",
  "created_at": "2026-03-15T10:00:00Z"
}
```

## Download File

```
GET /v1/files/{namespace}/{file_id}
```

Returns the file binary with appropriate `Content-Type` header.

## List Files

```
GET /v1/files/{namespace}?category=quarterly-report&limit=20
```

## Search Files

```
POST /v1/files/search
```

```json
{
  "namespace": "reports",
  "filename_contains": "Q1",
  "tag": "analysis",
  "limit": 10
}
```

## Get File Metadata

```
GET /v1/files/{namespace}/{file_id}/meta
```

## Delete File

```
DELETE /v1/files/{namespace}/{file_id}
```
