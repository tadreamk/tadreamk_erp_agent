# GET /task-projects/active

List Active Task Projects. Requires `task-projects` whitelist.

**Response:**
```json
{
  "items": [
    {
      "id": "uuid",
      "title": "string",
      "color": "string"
    }
  ]
}
```

**Errors:**
- `401` — Not authenticated
- `403` — No `task-projects` whitelist access
- `404` — Not found
