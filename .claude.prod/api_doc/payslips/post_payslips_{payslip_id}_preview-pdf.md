# POST /payslips/{payslip_id}/preview-pdf

Generate Payslip Preview Pdf. Requires `payslip` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| payslip_id | string |  |

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| preview_html | string | No |  |
| field_values | object | Yes |  |

**Response:**
```json
{
  "pdf_url": "string"
}
```

**Errors:**
- `422` — Validation Error
