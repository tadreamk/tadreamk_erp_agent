# GET /clients/owners

List Owner Usernames. Requires `client-management` whitelist.

**Response:**
```json
{}
```

**Errors:**
- `401` — Not authenticated
- `403` — No `client-management` whitelist access
- `404` — Not found
