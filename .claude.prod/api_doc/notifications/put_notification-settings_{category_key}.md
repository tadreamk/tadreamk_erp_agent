# PUT /notification-settings/{category_key}

Update Setting. Requires `notification-settings` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| category_key | string |  |

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| is_enabled | boolean | Yes |  |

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
