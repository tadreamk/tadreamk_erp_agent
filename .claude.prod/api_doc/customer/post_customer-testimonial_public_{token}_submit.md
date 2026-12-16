# POST /customer-testimonial/public/{token}/submit

Submit Public Testimonial. Public endpoint (no auth).

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| token | string |  |

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| company_name | string | Yes |  |
| company_web_url | string | No |  |
| representative_name | string | No |  |
| representative_position | string | No |  |
| testimonial_text | string | Yes |  |
| image_url | string | No |  |
| image_content_type | string | No |  |
| language | string | No |  |

**Response:**
```json
{
  "status": "string",
  "language": "string",
  "company_name": "string",
  "company_web_url": "string",
  "representative_name": "string",
  "representative_position": "string",
  "testimonial_text": "string",
  "image_url": "string",
  "submitted_at": "datetime"
}
```

**Errors:**
- `422` — Validation Error
