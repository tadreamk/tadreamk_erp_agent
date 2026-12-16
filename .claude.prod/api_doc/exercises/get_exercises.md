# GET /exercises

List Exercises. Requires `exercise` whitelist.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| status | ExerciseStatusEnum | No |  |
| tag_id | string | No |  |
| search | string | No |  |
| skip | integer | No |  |
| limit | integer | No |  |

**Response:**
```json
{
  "items": [
    {
      "id": "uuid",
      "title": "string",
      "content": "string",
      "status": "string",
      "tags": [
        {
          "id": "uuid",
          "name": "string",
          "status": "string"
        }
      ],
      "is_active": false,
      "created_at": "datetime",
      "created_by": "string",
      "updated_at": "datetime",
      "updated_by": "string"
    }
  ],
  "total": 0
}
```

**Errors:**
- `422` — Validation Error
