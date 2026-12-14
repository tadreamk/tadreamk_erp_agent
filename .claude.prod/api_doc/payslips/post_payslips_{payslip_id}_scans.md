# POST /payslips/{payslip_id}/scans

Upload Payslip Scan. Requires `payslip` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| payslip_id | string |  |

**Request Body:** `multipart/form-data`
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| file | string | Yes |  |

**Response:**
```json
{
  "id": "uuid",
  "payslip_workflow_id": "uuid",
  "version_number": 0,
  "file_url": "string",
  "filename": "string",
  "content_type": "string",
  "size_bytes": 0,
  "uploaded_by": "string",
  "created_at": "datetime"
}
```

**Errors:**
- `422` — Validation Error
