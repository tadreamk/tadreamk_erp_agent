# POST /commercial-documents/{document_id}/payments

Record Payment. Requires `commercial-documents` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| document_id | string |  |

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| paid_on | string | Yes |  |
| amount | number|string | Yes |  |
| currency | string | No |  |
| method | string | No |  |
| reference | string | No |  |
| note | string | No |  |
| proof_file_urls | array[object] | No |  |

**Response:**
```json
{
  "id": "uuid",
  "document_id": "uuid",
  "paid_on": "date",
  "amount": "string",
  "currency": "string",
  "method": "string",
  "reference": "string",
  "note": "string",
  "proof_file_urls": [],
  "created_at": "datetime",
  "created_by": "string",
  "created_by_preferred_name": "string"
}
```

**Errors:**
- `422` — Validation Error
