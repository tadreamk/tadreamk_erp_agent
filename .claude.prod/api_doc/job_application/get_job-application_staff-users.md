# GET /job-application/staff-users

List Staff Users. Requires `job-applications` whitelist.

**Response:**
```json
{
  "users": [
    "string"
  ]
}
```

**Errors:**
- `401` — Not authenticated
- `403` — No `job-applications` whitelist access
- `404` — Not found
