# PUT /employees/{username}

Update Employee. Requires `employees` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| username | string |  |

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| work_email | string | No |  |
| preferred_name | string | No |  |
| manager_username | string | No |  |
| is_active | boolean | No |  |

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
