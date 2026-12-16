# Payslips API

Base prefixes:
- `/payslips`
- `/payslips/by-expense`
- `/payslips/mine`
- `/payslips/mine/{payslip_id}`
- `/payslips/mine/{payslip_id}/preview-pdf`
- `/payslips/{payslip_id}`
- `/payslips/{payslip_id}/preview-pdf`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /payslips | `payslip` whitelist | List Payslips | [get_payslips.md](get_payslips.md) |
| POST | /payslips/batch-create | `payslip` whitelist | Batch Create Payslips | [post_payslips_batch-create.md](post_payslips_batch-create.md) |
| GET | /payslips/by-expense/{expense_id} | `payslip` whitelist | Get Payslip By Expense | [get_payslips_by-expense_{expense_id}.md](get_payslips_by-expense_{expense_id}.md) |
| GET | /payslips/mine | Authenticated employee | List My Payslips | [get_payslips_mine.md](get_payslips_mine.md) |
| GET | /payslips/mine/{payslip_id} | Authenticated employee | Get My Payslip | [get_payslips_mine_{payslip_id}.md](get_payslips_mine_{payslip_id}.md) |
| POST | /payslips/mine/{payslip_id}/preview-pdf | Authenticated employee | Generate My Payslip Preview Pdf | [post_payslips_mine_{payslip_id}_preview-pdf.md](post_payslips_mine_{payslip_id}_preview-pdf.md) |
| POST | /payslips/mine/{payslip_id}/preview-pdf/download | Authenticated employee | Download My Payslip Preview Pdf | [post_payslips_mine_{payslip_id}_preview-pdf_download.md](post_payslips_mine_{payslip_id}_preview-pdf_download.md) |
| GET | /payslips/mine/{payslip_id}/scans | Authenticated employee | List My Payslip Scans | [get_payslips_mine_{payslip_id}_scans.md](get_payslips_mine_{payslip_id}_scans.md) |
| POST | /payslips/mine/{payslip_id}/scans | Authenticated employee | Upload My Payslip Scan | [post_payslips_mine_{payslip_id}_scans.md](post_payslips_mine_{payslip_id}_scans.md) |
| GET | /payslips/{payslip_id} | `payslip` whitelist | Get Payslip | [get_payslips_{payslip_id}.md](get_payslips_{payslip_id}.md) |
| PUT | /payslips/{payslip_id} | `payslip` whitelist | Update Payslip | [put_payslips_{payslip_id}.md](put_payslips_{payslip_id}.md) |
| POST | /payslips/{payslip_id}/cancel | `payslip` whitelist | Cancel Payslip | [post_payslips_{payslip_id}_cancel.md](post_payslips_{payslip_id}_cancel.md) |
| POST | /payslips/{payslip_id}/decline | Authenticated employee | Decline Payslip | [post_payslips_{payslip_id}_decline.md](post_payslips_{payslip_id}_decline.md) |
| POST | /payslips/{payslip_id}/preview-pdf | `payslip` whitelist | Generate Payslip Preview Pdf | [post_payslips_{payslip_id}_preview-pdf.md](post_payslips_{payslip_id}_preview-pdf.md) |
| POST | /payslips/{payslip_id}/preview-pdf/download | `payslip` whitelist | Download Payslip Preview Pdf | [post_payslips_{payslip_id}_preview-pdf_download.md](post_payslips_{payslip_id}_preview-pdf_download.md) |
| GET | /payslips/{payslip_id}/scans | `payslip` whitelist | List Payslip Scans | [get_payslips_{payslip_id}_scans.md](get_payslips_{payslip_id}_scans.md) |
| POST | /payslips/{payslip_id}/scans | `payslip` whitelist | Upload Payslip Scan | [post_payslips_{payslip_id}_scans.md](post_payslips_{payslip_id}_scans.md) |
| POST | /payslips/{payslip_id}/sign | Authenticated employee | Sign Payslip | [post_payslips_{payslip_id}_sign.md](post_payslips_{payslip_id}_sign.md) |
| POST | /payslips/{payslip_id}/submit | `payslip` whitelist | Submit Payslip | [post_payslips_{payslip_id}_submit.md](post_payslips_{payslip_id}_submit.md) |
