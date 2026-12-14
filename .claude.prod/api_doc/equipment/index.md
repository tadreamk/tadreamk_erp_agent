# Equipment API

Base prefixes:
- `/equipment`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /equipment | `equipment-management` whitelist | List Equipment | [get_equipment.md](get_equipment.md) |
| POST | /equipment | `equipment-management` whitelist | Create Equipment | [post_equipment.md](post_equipment.md) |
| GET | /equipment/me | Authenticated employee | List My Equipment | [get_equipment_me.md](get_equipment_me.md) |
| GET | /equipment/{equipment_id} | `equipment-management` whitelist | Get Equipment | [get_equipment_{equipment_id}.md](get_equipment_{equipment_id}.md) |
| PUT | /equipment/{equipment_id} | `equipment-management` whitelist | Update Equipment | [put_equipment_{equipment_id}.md](put_equipment_{equipment_id}.md) |
