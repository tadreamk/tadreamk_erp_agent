# Personal Particular API

Base prefixes:
- `/personal-particular`
- `/personal-particulars`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /personal-particular/me | Authenticated employee | Get Me | [get_personal-particular_me.md](get_personal-particular_me.md) |
| GET | /personal-particulars/ | `personal-particulars` whitelist | List Personal Particulars | [get_personal-particulars_.md](get_personal-particulars_.md) |
| POST | /personal-particulars/ | `personal-particulars` whitelist | Create Personal Particular | [post_personal-particulars_.md](post_personal-particulars_.md) |
| DELETE | /personal-particulars/{username} | `personal-particulars` whitelist | Delete Personal Particular | [delete_personal-particulars_{username}.md](delete_personal-particulars_{username}.md) |
| GET | /personal-particulars/{username} | `personal-particulars` whitelist | Get Personal Particular | [get_personal-particulars_{username}.md](get_personal-particulars_{username}.md) |
| PUT | /personal-particulars/{username} | `personal-particulars` whitelist | Update Personal Particular | [put_personal-particulars_{username}.md](put_personal-particulars_{username}.md) |
