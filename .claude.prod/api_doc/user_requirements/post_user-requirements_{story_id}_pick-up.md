# POST /user-requirements/{story_id}/pick-up

Pick Up Story. Requires `user-requirements` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| story_id | string |  |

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
