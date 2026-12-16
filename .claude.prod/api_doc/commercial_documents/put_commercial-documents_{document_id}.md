# PUT /commercial-documents/{document_id}

Update Document. Requires `commercial-documents` whitelist.

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| document_id | string |  |

**Request Body:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| customer_id | string | No |  |
| parent_document_id | string | No |  |
| title | string | No |  |
| status | CommercialDocumentStatusEnum | No |  |
| currency | string | No |  |
| issue_date | string | No |  |
| due_date | string | No |  |
| valid_until | string | No |  |
| discount_amount | number|string | No |  |
| tax_amount | number|string | No |  |
| note | string | No |  |
| file_urls | array[object] | No |  |
| lines | array[CommercialDocumentLineInput] | No |  |

**Response:**
```json
{
  "id": "uuid",
  "doc_type": "string",
  "doc_number": "string",
  "customer_id": "uuid",
  "customer_name": "string",
  "parent_document_id": "uuid",
  "parent_doc_number": "string",
  "parent_doc_type": "string",
  "title": "string",
  "status": "string",
  "currency": "string",
  "issue_date": "date",
  "due_date": "date",
  "valid_until": "date",
  "subtotal": "string",
  "discount_amount": "string",
  "tax_amount": "string",
  "total_amount": "string",
  "paid_amount": "0",
  "balance_amount": "0",
  "payment_status": "not_applicable",
  "note": "string",
  "file_urls": [],
  "lines": [],
  "payments": [],
  "is_active": false,
  "created_at": "datetime",
  "created_by": "string",
  "created_by_preferred_name": "string",
  "updated_at": "datetime",
  "updated_by": "string",
  "updated_by_preferred_name": "string"
}
```

**Errors:**
- `422` — Validation Error
