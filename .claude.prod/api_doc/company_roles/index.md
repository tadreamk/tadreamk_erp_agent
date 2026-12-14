# Company Roles API

Base prefixes:
- `/company-role`
- `/company-roles`
- `/company-roles/{role_title}`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /company-role/me | Authenticated employee | Get My Roles | [get_company-role_me.md](get_company-role_me.md) |
| GET | /company-roles/ | `company-roles` whitelist | List Company Roles | [get_company-roles_.md](get_company-roles_.md) |
| GET | /company-roles/role-titles | `company-roles` whitelist | List Role Titles | [get_company-roles_role-titles.md](get_company-roles_role-titles.md) |
| DELETE | /company-roles/{role_title} | `company-roles` whitelist | Revoke Role | [delete_company-roles_{role_title}.md](delete_company-roles_{role_title}.md) |
| PUT | /company-roles/{role_title}/reassign | `company-roles` whitelist | Reassign Role | [put_company-roles_{role_title}_reassign.md](put_company-roles_{role_title}_reassign.md) |
