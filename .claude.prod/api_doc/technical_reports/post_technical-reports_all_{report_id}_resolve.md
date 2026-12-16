# POST /technical-reports/all/{report_id}/resolve

Mark Resolved Admin. Requires `technical-reports` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| report_id | string |  |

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
