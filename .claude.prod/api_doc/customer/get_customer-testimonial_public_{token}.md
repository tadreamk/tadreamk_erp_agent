# GET /customer-testimonial/public/{token}

Get Public Form. Public endpoint (no auth).

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| token | string |  |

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
