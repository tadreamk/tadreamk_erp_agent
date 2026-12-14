# GET /clients/{customer_id}/interactions

List Interactions. Requires `client-management` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| customer_id | string |  |

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| entry_type | InteractionEntryTypeEnum | No |  |
| skip | integer | No |  |
| limit | integer | No |  |

**Response:**
```json
{
  "items": [
    {
      "id": "uuid",
      "customer_id": "uuid",
      "channel": "string",
      "direction": "string",
      "entry_type": "string",
      "occurred_at": "datetime",
      "subject": "string",
      "summary": "string",
      "attendees": "string",
      "outcome": "string",
      "next_action": "string",
      "next_action_due": "date",
      "attachment_urls": [
        {}
      ],
      "linked_documents": [
        {
          "id": "uuid",
          "doc_type": "string",
          "doc_number": "string",
          "title": "string",
          "status": "string",
          "currency": "string",
          "total_amount": 0.0,
          "issue_date": "date"
        }
      ],
      "created_at": "datetime",
      "created_by": "string",
      "created_by_preferred_name": "string",
      "updated_at": "datetime",
      "updated_by": "string",
      "updated_by_preferred_name": "string"
    }
  ],
  "total": 0
}
```

**Errors:**
- `422` — Validation Error
