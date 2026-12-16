# POST /customer-testimonial/public/{token}/image

Upload Public Image. Public endpoint (no auth).

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| token | string |  |

**Request Body:** `multipart/form-data`
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| file | string | Yes |  |

**Response:**
```json
{
  "url": "string",
  "content_type": "string"
}
```

**Errors:**
- `422` — Validation Error
