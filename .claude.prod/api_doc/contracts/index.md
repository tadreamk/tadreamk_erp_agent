# Contracts API

Base prefixes:
- `/contract`
- `/contract/me`
- `/contracts`
- `/contracts/{contract_id}`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /contract/me | Authenticated employee | List My Contracts | [get_contract_me.md](get_contract_me.md) |
| GET | /contract/me/{contract_id} | Authenticated employee | Get My Contract | [get_contract_me_{contract_id}.md](get_contract_me_{contract_id}.md) |
| GET | /contracts/ | `contracts` whitelist | List Contracts | [get_contracts_.md](get_contracts_.md) |
| POST | /contracts/ | `contracts` whitelist | Create Contract | [post_contracts_.md](post_contracts_.md) |
| GET | /contracts/{contract_id} | `contracts` whitelist | Get Contract | [get_contracts_{contract_id}.md](get_contracts_{contract_id}.md) |
| PUT | /contracts/{contract_id} | `contracts` whitelist | Update Contract | [put_contracts_{contract_id}.md](put_contracts_{contract_id}.md) |
| POST | /contracts/{contract_id}/deactivate | `contracts` whitelist | Deactivate Contract | [post_contracts_{contract_id}_deactivate.md](post_contracts_{contract_id}_deactivate.md) |
| POST | /contracts/{contract_id}/reactivate | `contracts` whitelist | Reactivate Contract | [post_contracts_{contract_id}_reactivate.md](post_contracts_{contract_id}_reactivate.md) |
