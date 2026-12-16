# DELETE /customer/{customer_id}

Soft Delete Customer. Requires `customer-management` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| customer_id | string |  |

**Response:**
```json
{
  "id": "uuid",
  "title": "string",
  "first_name": "string",
  "last_name": "string",
  "position": "string",
  "company_name": "string",
  "email": "string",
  "phone": "string",
  "address": "string",
  "country": "string",
  "website": "string",
  "linkedin": "string",
  "industry": "string",
  "source": "string",
  "note": "string",
  "is_active": false,
  "client_status": "string",
  "owner_username": "string",
  "owner_preferred_name": "string",
  "client_since": "date",
  "payment_terms": "string",
  "billing_currency": "string",
  "last_interaction_at": "datetime",
  "next_follow_up_at": "date",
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
