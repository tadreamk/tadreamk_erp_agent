# DELETE /company-roles/{role_title}

Revoke Role. Requires `company-roles` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| role_title | string |  |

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
