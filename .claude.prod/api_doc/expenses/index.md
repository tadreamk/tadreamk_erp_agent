# Expenses API

Base prefixes:
- `/expenses`
- `/expenses/{expense_id}`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /expenses | `expense-management` whitelist | List Expenses | [get_expenses.md](get_expenses.md) |
| POST | /expenses | `expense-management` whitelist | Create Expense Route | [post_expenses.md](post_expenses.md) |
| DELETE | /expenses/{expense_id} | `expense-management` whitelist | Soft Delete Expense Route | [delete_expenses_{expense_id}.md](delete_expenses_{expense_id}.md) |
| GET | /expenses/{expense_id} | `expense-management` whitelist | Get Expense | [get_expenses_{expense_id}.md](get_expenses_{expense_id}.md) |
| PUT | /expenses/{expense_id} | `expense-management` whitelist | Update Expense Route | [put_expenses_{expense_id}.md](put_expenses_{expense_id}.md) |
| PUT | /expenses/{expense_id}/allocation | `expense-management` whitelist | Update Expense Allocation Route | [put_expenses_{expense_id}_allocation.md](put_expenses_{expense_id}_allocation.md) |
| POST | /expenses/{expense_id}/approve | `expense-management` whitelist | Approve Expense Route | [post_expenses_{expense_id}_approve.md](post_expenses_{expense_id}_approve.md) |
| POST | /expenses/{expense_id}/reject | `expense-management` whitelist | Reject Expense Route | [post_expenses_{expense_id}_reject.md](post_expenses_{expense_id}_reject.md) |
| POST | /expenses/{expense_id}/submit | `expense-management` whitelist | Submit Expense Route | [post_expenses_{expense_id}_submit.md](post_expenses_{expense_id}_submit.md) |
