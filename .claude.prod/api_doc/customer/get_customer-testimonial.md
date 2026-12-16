# GET /customer-testimonial

List Testimonials. Public endpoint (no auth).

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| status | string | No |  |
| search | string | No |  |
| skip | integer | No |  |
| limit | integer | No |  |

**Response:**
```json
[
  {
    "id": "uuid",
    "share_token": "string",
    "company_name": "string",
    "representative_name": "string",
    "representative_position": "string",
    "testimonial_text": "string",
    "image_url": "string",
    "status": "string",
    "created_by": "string",
    "submitted_at": "datetime",
    "created_at": "datetime",
    "updated_at": "datetime"
  }
]
```

**Errors:**
- `422` — Validation Error
