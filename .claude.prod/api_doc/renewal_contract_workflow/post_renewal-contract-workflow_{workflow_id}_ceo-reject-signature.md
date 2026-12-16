# POST /renewal-contract-workflow/{workflow_id}/ceo-reject-signature

Ceo Reject Signature. Public endpoint (no auth).

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| workflow_id | string |  |

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| reason | string | No |  |

**Response:**
```json
{
  "id": "uuid",
  "employee_username": "string",
  "employee_preferred_name": "string",
  "hr_username": "string",
  "hr_preferred_name": "string",
  "ceo_username": "string",
  "ceo_preferred_name": "string",
  "template_id": "uuid",
  "template": {
    "id": "uuid",
    "title": "string",
    "description": "string",
    "category": "string",
    "fields": [
      {
        "field_key": "string",
        "title": "string",
        "data_type": "string",
        "description": "string",
        "options": [
          "string"
        ],
        "input_by_role": "string",
        "input_by_username": "string",
        "section": "string",
        "group": "string",
        "default_value": {}
      }
    ],
    "pdf_url": "string",
    "is_active": false,
    "created_at": "datetime",
    "updated_at": "datetime"
  },
  "previous_contract_id": "uuid",
  "previous_contract": {
    "id": "uuid",
    "position": "string",
    "start_date": "string",
    "employment_end_date": "string",
    "contract_pay_type": "string",
    "is_active": false
  },
  "new_contract_id": "uuid",
  "new_contract": {
    "id": "uuid",
    "position": "string",
    "start_date": "string",
    "employment_end_date": "string",
    "contract_pay_type": "string",
    "is_active": false
  },
  "status": "string",
  "field_values": {},
  "pdf_url": "string",
  "employee_pdf_url": "string",
  "sent_for_ceo_confirmation_at": "datetime",
  "ceo_confirmed_at": "datetime",
  "talent_submitted_at": "datetime",
  "sent_to_ceo_at": "datetime",
  "is_active": false,
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

**Errors:**
- `422` — Validation Error
