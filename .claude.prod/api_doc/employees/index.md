# Employees API

Base prefixes:
- `/employee`
- `/employees`
- `/employees/{username}`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /employee/colleagues | Authenticated employee | List Colleagues | [get_employee_colleagues.md](get_employee_colleagues.md) |
| GET | /employee/me | Authenticated employee | Get Me | [get_employee_me.md](get_employee_me.md) |
| GET | /employees/ | `employees` whitelist | List Employees | [get_employees_.md](get_employees_.md) |
| POST | /employees/ | `employees` whitelist | Create Employee | [post_employees_.md](post_employees_.md) |
| GET | /employees/active | `employees` whitelist | List Active For Picker | [get_employees_active.md](get_employees_active.md) |
| GET | /employees/stats | `employees` whitelist | Get Stats | [get_employees_stats.md](get_employees_stats.md) |
| GET | /employees/{username} | `employees` whitelist | Get Employee | [get_employees_{username}.md](get_employees_{username}.md) |
| PUT | /employees/{username} | `employees` whitelist | Update Employee | [put_employees_{username}.md](put_employees_{username}.md) |
| POST | /employees/{username}/deactivate | `employees` whitelist | Deactivate Employee | [post_employees_{username}_deactivate.md](post_employees_{username}_deactivate.md) |
| POST | /employees/{username}/reactivate | `employees` whitelist | Reactivate Employee | [post_employees_{username}_reactivate.md](post_employees_{username}_reactivate.md) |
