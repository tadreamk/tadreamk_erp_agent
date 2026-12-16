# GET /commercial-documents

List Documents. Requires `commercial-documents` whitelist.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| doc_type | CommercialDocumentTypeEnum | No |  |
| status | CommercialDocumentStatusEnum | No |  |
| customer_id | string | No |  |
| search | string | No |  |
| overdue_only | boolean | No |  |
| skip | integer | No |  |
| limit | integer | No |  |

**Response:**
```json
{
  "items": [
    {
      "id": "uuid",
      "doc_type": "string",
      "doc_number": "string",
      "customer_id": "uuid",
      "customer_name": "string",
      "title": "string",
      "status": "string",
      "currency": "string",
      "issue_date": "date",
      "due_date": "date",
      "total_amount": "string",
      "paid_amount": "0",
      "balance_amount": "0",
      "payment_status": "not_applicable",
      "created_at": "datetime"
    }
  ],
  "total": 0,
  "stats": {
    "quotation_count": 0,
    "contract_count": 0,
    "invoice_count": 0,
    "receipt_count": 0,
    "total_invoiced": "0",
    "total_outstanding": "0",
    "total_overdue": "0",
    "received_this_month": "0"
  }
}
```

**Errors:**
- `422` — Validation Error
