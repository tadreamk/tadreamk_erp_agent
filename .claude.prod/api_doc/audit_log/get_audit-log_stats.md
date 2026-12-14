# GET /audit-log/stats

Get Audit Log Stats. Requires `audit-log` whitelist.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| occurred_after | string | No |  |
| occurred_before | string | No |  |

**Response:**
```json
{
  "by_endpoint": {},
  "total": 0
}
```

**Errors:**
- `422` — Validation Error
