# GET /contracts/

List Contracts. Requires `contracts` whitelist.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| search | string | No |  |
| include_inactive_employees | boolean | No |  |
| include_inactive_contracts | boolean | No |  |
| page | integer | No |  |
| limit | integer | No |  |

**Response:**
```json
{
  "entries": [
    {
      "id": "uuid",
      "username": "string",
      "preferred_name": "string",
      "position": "string",
      "start_date": "date",
      "employment_type": "string",
      "contract_pay_type": "string",
      "is_active": false,
      "is_currently_effective": false
    }
  ],
  "total": 0,
  "page": 0,
  "limit": 0
}
```

**Errors:**
- `422` — Validation Error
