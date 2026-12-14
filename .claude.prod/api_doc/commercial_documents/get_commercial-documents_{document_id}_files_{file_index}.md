# GET /commercial-documents/{document_id}/files/{file_index}

Stream Document File. Requires `commercial-documents` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| document_id | string |  |
| file_index | integer |  |

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| download | boolean | No |  |

**Response:**
```json
{}
```

**Errors:**
- `422` — Validation Error
