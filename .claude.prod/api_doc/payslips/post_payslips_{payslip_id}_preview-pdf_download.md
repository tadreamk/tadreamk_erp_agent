# POST /payslips/{payslip_id}/preview-pdf/download

Download Payslip Preview Pdf. Requires `payslip` whitelist.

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
{}
```

**Errors:**
- `422` — Validation Error
