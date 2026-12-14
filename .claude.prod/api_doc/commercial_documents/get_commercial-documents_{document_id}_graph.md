# GET /commercial-documents/{document_id}/graph

Get Document Graph. Requires `commercial-documents` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| document_id | string |  |

**Response:**
```json
{
  "root_id": "string",
  "focus_id": "string",
  "client_name": "string",
  "currency": "HKD",
  "nodes": [],
  "edges": [],
  "total_invoiced": "0",
  "total_received": "0",
  "total_outstanding": "0"
}
```

**Errors:**
- `422` — Validation Error
