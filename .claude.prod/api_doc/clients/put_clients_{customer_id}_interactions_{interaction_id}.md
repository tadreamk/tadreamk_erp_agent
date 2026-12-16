# PUT /clients/{customer_id}/interactions/{interaction_id}

Update Interaction. Requires `client-management` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| customer_id | string |  |
| interaction_id | string |  |

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| channel | InteractionChannelEnum | No |  |
| direction | InteractionDirectionEnum | No |  |
| entry_type | InteractionEntryTypeEnum | No |  |
| occurred_at | string | No |  |
| subject | string | No |  |
| summary | string | No |  |
| attendees | string | No |  |
| outcome | string | No |  |
| next_action | string | No |  |
| next_action_due | string | No |  |
| attachment_urls | array[object] | No |  |
| document_ids | array[string] | No |  |

**Response:**
```json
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
```

**Errors:**
- `422` — Validation Error
