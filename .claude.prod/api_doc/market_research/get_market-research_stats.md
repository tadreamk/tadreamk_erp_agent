# GET /market-research/stats

Get Stats. Requires `market-research` whitelist.

**Response:**
```json
{
  "total": 0,
  "average_score": 0.0,
  "tier_distribution": {}
}
```

**Errors:**
- `401` — Not authenticated
- `403` — No `market-research` whitelist access
- `404` — Not found
