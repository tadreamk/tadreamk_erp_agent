# GET /notification-settings/

List Settings. Requires `notification-settings` whitelist.

**Response:**
```json
{
  "entries": [
    {
      "id": "string",
      "category_key": "string",
      "description": "string",
      "is_enabled": false,
      "is_locked": false,
      "updated_by": "string",
      "updated_at": "datetime",
      "created_at": "datetime"
    }
  ],
  "total": 0
}
```

**Errors:**
- `401` — Not authenticated
- `403` — No `notification-settings` whitelist access
- `404` — Not found
