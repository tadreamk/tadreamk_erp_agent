# POST /user-requirements/annotations/{annotation_id}/replies

Create Reply. Requires `user-requirements` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| annotation_id | string |  |

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| comment | string | Yes |  |

**Response:**
```json
{
  "success": false,
  "message": "string",
  "data": {}
}
```

**Errors:**
- `422` — Validation Error
