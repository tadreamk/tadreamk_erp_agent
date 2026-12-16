# GET /clients

List Clients. Requires `client-management` whitelist.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| client_status | ClientStatusEnum | No |  |
| owner_username | string | No |  |
| industry | CustomerIndustryEnum | No |  |
| follow_up_due | boolean | No |  |
| search | string | No |  |
| skip | integer | No |  |
| limit | integer | No |  |

**Response:**
```json
{
  "items": [
    {
      "id": "uuid",
      "first_name": "string",
      "last_name": "string",
      "company_name": "string",
      "email": "string",
      "phone": "string",
      "industry": "string",
      "source": "string",
      "client_status": "string",
      "owner_username": "string",
      "owner_preferred_name": "string",
      "client_since": "date",
      "billing_currency": "string",
      "last_interaction_at": "datetime",
      "days_since_contact": 0,
      "next_follow_up_at": "date",
      "overdue_follow_up": false,
      "document_count": 0,
      "outstanding_amount": "0",
      "received_amount": "0"
    }
  ],
  "total": 0,
  "stats": {
    "total_clients": 0,
    "active_clients": 0,
    "prospects": 0,
    "dormant_clients": 0,
    "overdue_follow_ups": 0,
    "total_outstanding": "0"
  }
}
```

**Errors:**
- `422` — Validation Error
