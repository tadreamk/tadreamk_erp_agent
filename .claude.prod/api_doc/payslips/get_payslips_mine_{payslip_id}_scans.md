# GET /payslips/mine/{payslip_id}/scans

List My Payslip Scans. Requires authentication.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| payslip_id | string |  |

**Response:**
```json
[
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
]
```

**Errors:**
- `422` — Validation Error
