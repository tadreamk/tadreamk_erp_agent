# PUT /bank-accounts/{username}

Upsert Bank Account. Requires `bank-accounts` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| username | string |  |

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| bank_name | string | No |  |
| bank_code | string | No |  |
| branch_code | string | No |  |
| bank_account_number | string | No |  |
| bank_beneficiary_name | string | No |  |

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
