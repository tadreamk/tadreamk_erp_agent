# POST /clients/{customer_id}/timeline-attachments

Upload Timeline Attachment. Requires `client-management` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| customer_id | string |  |

**Request Body:** `multipart/form-data`
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| file | string | Yes |  |

**Response:**
```json
{}
```

**Errors:**
- `422` — Validation Error
