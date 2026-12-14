# GET /employees/active

List Active For Picker. Requires `employees` whitelist.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| q | string | No |  |

**Response:**
```json
{
  "entries": [
    {
      "username": "string",
      "preferred_name": "string",
      "work_email": "string"
    }
  ]
}
```

**Errors:**
- `422` — Validation Error
