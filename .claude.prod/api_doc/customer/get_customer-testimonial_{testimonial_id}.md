# GET /customer-testimonial/{testimonial_id}

Get Testimonial. Public endpoint (no auth).

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| testimonial_id | string |  |

**Response:**
```json
{
  "id": "uuid",
  "share_token": "string",
  "company_name": "string",
  "company_web_url": "string",
  "representative_name": "string",
  "representative_position": "string",
  "testimonial_text": "string",
  "image_url": "string",
  "image_content_type": "string",
  "language": "string",
  "status": "string",
  "created_by": "string",
  "submitted_at": "datetime",
  "is_active": false,
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

**Errors:**
- `422` — Validation Error
