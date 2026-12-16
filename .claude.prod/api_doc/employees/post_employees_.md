# POST /employees/

Create Employee. Requires `employees` whitelist.

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| username | string | Yes |  |
| work_email | string | Yes |  |
| preferred_name | string | Yes |  |
| manager_username | string | No |  |

**Response:**
```json
{
  "success": false,
  "message": "string",
  "data": {}
}
```

**Errors:**
- `422` — Validation Error
