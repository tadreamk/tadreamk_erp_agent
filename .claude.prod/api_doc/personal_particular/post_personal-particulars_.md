# POST /personal-particulars/

Create Personal Particular. Requires `personal-particulars` whitelist.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| username | string | Yes |  |

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| family_name_english | string | No |  |
| first_name_english | string | No |  |
| full_name_chinese | string | No |  |
| hkid | string | No |  |
| date_of_birth | string | No |  |
| gender | string | No |  |
| mobile_phone | string | No |  |
| personal_email | string | No |  |
| residential_address | string | No |  |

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
