# GET /document-templates

List Document Templates. Requires `document-templates` whitelist.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| category | DocumentTemplateCategoryEnum | No |  |
| skip | integer | No |  |
| limit | integer | No |  |

**Response:**
```json
{
  "templates": [
    {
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
    }
  ],
  "total": 0
}
```

**Errors:**
- `422` — Validation Error
