# GET /librarian/conversations/{conversation_id}/messages

List Messages. Requires `librarian` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| conversation_id | string |  |

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| limit | integer | No |  |
| offset | integer | No |  |

**Response:**
```json
{
  "messages": [
    {
      "id": "uuid",
      "user_query": "string",
      "bot_response": "string",
      "created_at": "datetime",
      "proposal": {
        "proposal_id": "string",
        "kind": "string",
        "matched_endpoint": "string",
        "http_method": "string",
        "path": "string",
        "request_body": {},
        "human_summary": "",
        "draft_title": "string",
        "draft_body": "string",
        "item_url_template": "string",
        "response_id_field": "string"
      }
    }
  ],
  "total": 0
}
```

**Errors:**
- `422` — Validation Error
