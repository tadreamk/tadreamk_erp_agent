# GET /company-roles/role-titles

List Role Titles. Requires `company-roles` whitelist.

**Response:**
```json
{
  "entries": [
    {
      "role_title": "string",
      "role_description": "string",
      "holder": {
        "username": "string",
        "preferred_name": "string"
      }
    }
  ]
}
```

**Errors:**
- `401` — Not authenticated
- `403` — No `company-roles` whitelist access
- `404` — Not found
