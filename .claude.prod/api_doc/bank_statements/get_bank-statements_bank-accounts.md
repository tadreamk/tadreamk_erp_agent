# GET /bank-statements/bank-accounts

List Distinct Bank Accounts. Requires `bank-statements` whitelist.

**Response:**
```json
{
  "items": [
    {
      "bank_name": "string",
      "account_number": "string"
    }
  ]
}
```

**Errors:**
- `401` — Not authenticated
- `403` — No `bank-statements` whitelist access
- `404` — Not found
