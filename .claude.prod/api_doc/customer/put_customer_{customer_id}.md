# PUT /customer/{customer_id}

Update Customer. Requires `customer-management` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| customer_id | string |  |

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| title | CustomerTitleEnum | No |  |
| first_name | string | No |  |
| last_name | string | No |  |
| position | string | No |  |
| company_name | string | No |  |
| email | string | No |  |
| phone | string | No |  |
| address | string | No |  |
| country | string | No |  |
| website | string | No |  |
| linkedin | string | No |  |
| industry | CustomerIndustryEnum | No |  |
| source | CustomerSourceEnum | No |  |
| note | string | No |  |
| client_status | ClientStatusEnum | No |  |
| owner_username | string | No |  |
| client_since | string | No |  |
| payment_terms | string | No |  |
| billing_currency | string | No |  |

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
