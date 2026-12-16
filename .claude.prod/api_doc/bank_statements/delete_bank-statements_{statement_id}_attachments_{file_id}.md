# DELETE /bank-statements/{statement_id}/attachments/{file_id}

Detach Bank Statement Attachment. Requires `bank-statements` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| statement_id | string |  |
| file_id | string |  |

**Response:**
```json
{}
```

**Errors:**
- `422` — Validation Error
