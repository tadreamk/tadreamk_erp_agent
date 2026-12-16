# GET /task-projects/{project_id}

Get Task Project. Requires `task-projects` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| project_id | string |  |

**Response:**
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string",
  "color": "string",
  "is_active": false,
  "created_at": "datetime",
  "created_by": "string",
  "created_by_preferred_name": "string",
  "updated_at": "datetime",
  "updated_by": "string",
  "updated_by_preferred_name": "string"
}
```

**Errors:**
- `422` — Validation Error
