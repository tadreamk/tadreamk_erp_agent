# GET /hr-requests/all

List All Requests. Requires `hr-request` whitelist.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| status | string | No |  |
| q | string | No |  |
| page | integer | No |  |
| limit | integer | No |  |

**Response:**
```json
{
  "entries": [
    {
      "id": "uuid",
      "title": "string",
      "description": "string",
      "status": "open",
      "attachments": [
        {}
      ],
      "finished_at": "datetime",
      "created_at": "datetime",
      "created_by": "string",
      "requester": {
        "username": "string",
        "preferred_name": "string",
        "work_email": "string"
      }
    }
  ],
  "total": 0,
  "page": 0,
  "limit": 0
}
```

**Errors:**
- `422` — Validation Error
