# GET /personal-particulars/

List Personal Particulars. Requires `personal-particulars` whitelist.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| search | string | No |  |
| include_inactive | boolean | No |  |
| page | integer | No |  |
| limit | integer | No |  |

**Response:**
```json
{
  "entries": [
    {
      "username": "string",
      "preferred_name": "string",
      "family_name_english": "string",
      "first_name_english": "string",
      "full_name_chinese": "string",
      "mobile_phone": "string",
      "is_active": false
    }
  ],
  "total": 0,
  "page": 0,
  "limit": 0
}
```

**Errors:**
- `422` — Validation Error
