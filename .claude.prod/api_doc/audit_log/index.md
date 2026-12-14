# Audit Log API

Base prefixes:
- `/audit-log`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /audit-log/ | `audit-log` whitelist | List Audit Log | [get_audit-log_.md](get_audit-log_.md) |
| GET | /audit-log/stats | `audit-log` whitelist | Get Audit Log Stats | [get_audit-log_stats.md](get_audit-log_stats.md) |
