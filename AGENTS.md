# Agent Instructions

## API Documentation Context

Before responding to user queries related to the API, endpoints, data models, or integration:

1. **Scan the `api_doc/` folder** — Each module has its own subfolder with `index.md` (overview + endpoint table) and per-endpoint markdown files. Read the relevant `api_doc/<module>/index.md` first, then specific endpoint docs as needed.

   The full module list (46 modules, generated from the v2 OpenAPI):

   ```
   articles, audit_log, bank_accounts, bank_statements, clients, comments,
   commercial_documents, company_events, company_roles, contracts, customer,
   customer_requirements, document_templates, employees, equipment, exercise_tags,
   exercises, expense_categories, expenses, funding_opportunities, funding_sources,
   grammar, health, hr_ops, hr_requests, job_application, job_posts, leave,
   librarian, market_research, notifications, onboarding, payslips, personal_notes,
   personal_particular, rachel_ai, reimbursement, renewal_contract_workflow,
   task_ai_instructions, task_projects, task_recurrences, tasks, technical_reports,
   timesheets, user_requirements, whitelist
   ```

   Do not guess module names — list the directory before citing one.

2. **Three modules carry a `## How to use this module` section** after the endpoint table. Read it before answering; it explains the derived fields and ordering rules the endpoint tables alone cannot convey:

   - **`clients`** — the current CRM surface. Dashboard with stats, client CRUD, the interaction timeline (entry types, attendees, attachments, linked commercial documents), the document picker, and the per-client commercial summary. Gated by `client-management`.
   - **`commercial_documents`** — quotation / contract / invoice / receipt / NDA registry. Server-issued numbering, parent chaining, derived payment posture, attachment upload, backend-streamed PDF reads. Gated by `commercial-documents`.
   - **`customer`** — **legacy**. Kept for backward compatibility only; reads and writes the same `customers` rows as `clients`. Prefer `clients` for new work.

3. **Use the documentation as the source of truth** — Base your answers on the specifications in `api_doc/`. Follow the documented request/response schemas, status workflows, and conventions.

4. **Cite specific docs when relevant** — If answering about a particular endpoint or module, reference the relevant `api_doc/<module>/` file and section to keep responses accurate and traceable.

## Regenerating this documentation

Do not hand-edit `api_doc/` — the generator wipes the directory on every run. To refresh it after an ERP API change, run the `local-update-api-doc` skill, which regenerates from `fullstack_erp_v2` OpenAPI via `app.openapi()` and then rewrites the module list in this file and in `.claude.prod/skills/erp-general-query/SKILL.md`.
