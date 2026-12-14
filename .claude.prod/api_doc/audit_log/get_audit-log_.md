# GET /audit-log/

List Audit Log. Requires `audit-log` whitelist.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caller_username | string | No |  |
| target_username | string | No |  |
| endpoint | string | No |  |
| occurred_after | string | No |  |
| occurred_before | string | No |  |
| page | integer | No |  |
| limit | integer | No |  |

**Response:**
```json
{
  "entries": [
    {
      "id": "uuid",
      "occurred_at": "datetime",
      "caller_username": "string",
      "caller_preferred_name": "string",
      "endpoint": "string",
      "method": "string",
      "target_username": "string",
      "target_preferred_name": "string",
      "row_count": 0,
      "fields_touched": "string"
    }
  ],
  "total": 0,
  "page": 0,
  "limit": 0
}
```

**Errors:**
- `422` — Validation Error
