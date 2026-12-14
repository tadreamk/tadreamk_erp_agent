# DELETE /commercial-documents/{document_id}/payments/{payment_id}

Delete Payment. Requires `commercial-documents` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| document_id | string |  |
| payment_id | string |  |

**Response:**
No content (`204`).

**Errors:**
- `422` — Validation Error
