# DELETE /clients/{customer_id}/interactions/{interaction_id}

Delete Interaction. Requires `client-management` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| customer_id | string |  |
| interaction_id | string |  |

**Response:**
No content (`204`).

**Errors:**
- `422` — Validation Error
