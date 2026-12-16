# Bank Accounts API

Base prefixes:
- `/bank-account`
- `/bank-accounts`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /bank-account/me | Authenticated employee | Get Me | [get_bank-account_me.md](get_bank-account_me.md) |
| GET | /bank-accounts/ | `bank-accounts` whitelist | List Bank Accounts | [get_bank-accounts_.md](get_bank-accounts_.md) |
| DELETE | /bank-accounts/{username} | `bank-accounts` whitelist | Delete Bank Account | [delete_bank-accounts_{username}.md](delete_bank-accounts_{username}.md) |
| GET | /bank-accounts/{username} | `bank-accounts` whitelist | Get Bank Account | [get_bank-accounts_{username}.md](get_bank-accounts_{username}.md) |
| PUT | /bank-accounts/{username} | `bank-accounts` whitelist | Upsert Bank Account | [put_bank-accounts_{username}.md](put_bank-accounts_{username}.md) |
