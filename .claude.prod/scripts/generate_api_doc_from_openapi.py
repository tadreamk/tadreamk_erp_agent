#!/usr/bin/env python3
"""Regenerate .claude.prod/api_doc from fullstack_erp_v2 OpenAPI."""
import argparse
import inspect
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

MODULE_RULES = [
    (r"^/articles", "articles", "Articles"),
    (r"^/audit-log", "audit_log", "Audit Log"),
    (r"^/bank-accounts|^/bank-account", "bank_accounts", "Bank Accounts"),
    (r"^/bank-statements", "bank_statements", "Bank Statements"),
    (r"^/comments", "comments", "Comments"),
    (r"^/calendar/company-events", "company_events", "Company Events"),
    (r"^/company-roles|^/company-role", "company_roles", "Company Roles"),
    (r"^/commercial-documents", "commercial_documents", "Commercial Documents"),
    (r"^/contracts|^/contract", "contracts", "Contracts"),
    (r"^/customer-requirements", "customer_requirements", "Customer Requirements"),
    (r"^/customer", "customer", "Customer"),
    (r"^/clients|^/client", "clients", "Clients"),
    (r"^/document-templates", "document_templates", "Document Templates"),
    (r"^/employees|^/employee", "employees", "Employees"),
    (r"^/equipment", "equipment", "Equipment"),
    (r"^/exercise-tags", "exercise_tags", "Exercise Tags"),
    (r"^/exercises", "exercises", "Exercises"),
    (r"^/expense-categories", "expense_categories", "Expense Categories"),
    (r"^/expenses", "expenses", "Expenses"),
    (r"^/funding-opportunities", "funding_opportunities", "Funding Opportunities"),
    (r"^/funding-sources", "funding_sources", "Funding Sources"),
    (r"^/grammar", "grammar", "Grammar"),
    (r"^/hr-ops|^/talent/hr-ops", "hr_ops", "HR Ops"),
    (r"^/hr-requests", "hr_requests", "HR Requests"),
    (r"^/job-application", "job_application", "Job Application"),
    (r"^/job-posts", "job_posts", "Job Posts"),
    (r"^/leave", "leave", "Leave"),
    (r"^/librarian", "librarian", "Librarian"),
    (r"^/market-research", "market_research", "Market Research"),
    (r"^/notifications|^/notification-settings", "notifications", "Notifications"),
    (r"^/onboarding|^/talent/onboarding", "onboarding", "Onboarding"),
    (r"^/payslips", "payslips", "Payslips"),
    (r"^/personal-note", "personal_notes", "Personal Notes"),
    (r"^/personal-particulars|^/personal-particular", "personal_particular", "Personal Particular"),
    (r"^/rachel-ai", "rachel_ai", "Rachel AI"),
    (r"^/reimbursement", "reimbursement", "Reimbursement"),
    (r"^/renewal-contract-workflow|^/talent/renewal-contract-workflow|^/talent/my-documents", "renewal_contract_workflow", "Renewal Contract Workflow"),
    (r"^/task-ai-instructions", "task_ai_instructions", "Task AI Instructions"),
    (r"^/task-projects", "task_projects", "Task Projects"),
    (r"^/tasks/recurrences", "task_recurrences", "Task Recurrences"),
    (r"^/tasks", "tasks", "Tasks"),
    (r"^/technical-reports", "technical_reports", "Technical Reports"),
    (r"^/timesheets", "timesheets", "Timesheets"),
    (r"^/user-requirements", "user_requirements", "User Requirements"),
    (r"^/whitelist", "whitelist", "Whitelist"),
]


def module_for(path: str):
    for pat, slug, title in MODULE_RULES:
        if re.search(pat, path):
            return slug, title
    return "misc", "Misc"


# Hand-written "how to use this module" guides, injected into each module's
# index.md. They live here rather than as loose markdown because `generate()`
# wipes the output directory on every run — a note written directly into
# api_doc/ would be silently destroyed by the next regeneration.
USAGE_NOTES = {
    "customer": """\
## How to use this module

**Legacy surface.** `/customer` predates the Client Management unification and
is kept only for backward compatibility — external callers and older
integrations address it by name. It reads and writes the same `customers` rows
as `/clients`, so the two are interchangeable in effect.

**Prefer `/clients` for new work.** Everything this module does is also
available there under the `client-management` whitelist, including create,
update, and soft-delete. Reach for `/customer` only when you are maintaining a
caller that already targets it.

### The workflow

1. **Create the client.** `POST /customer` — only `first_name` and `last_name`
   are required. `company_name` is optional, so an individual and a company are
   the same shape of record (the list falls back to the person's name when
   `company_name` is empty). `POST /clients` performs the identical insert.

2. **Fill in the relationship block.** These five fields turn a bare contact
   into a tracked client, and they are what the `clients` dashboard reads:

   | Field | Meaning |
   |---|---|
   | `client_status` | `prospect` / `qualified` / `active` / `dormant` / `churned` |
   | `owner_username` | the employee who owns the relationship |
   | `client_since` | when the relationship started |
   | `payment_terms` | free text, e.g. `Net 30` |
   | `billing_currency` | 3-letter ISO-4217, normalised to uppercase |

   `client_status` is **not** derived from activity — a client that has gone
   quiet stays `active` until someone changes it. Use the `clients` module's
   `days_since_contact` to find silent accounts, not `client_status`.

3. **Edit.** `PUT /customer/{customer_id}` is a partial update; at least one
   editable field must be present (an empty body is rejected with 422).

4. **Delete.** `DELETE /customer/{customer_id}` soft-deletes.

### Fields you must not send

`last_interaction_at` and `next_follow_up_at` appear in responses but are
**not** accepted in a request body. They are caches owned by the interaction
log — the `clients` module refreshes them on every interaction write. Sending
them is ignored at best and would be overwritten at the next interaction.

### Things that will bite

- `industry`, `source`, and `title` validate against fixed enums, not free
  text. `source` values are capitalised (`"Referral"`, `"Cold Call"`,
  `"Social Media"`), unlike most other enums in this API which are lowercase.
- Creating a client here does **not** create a quotation or invoice — those
  live in `commercial_documents` and take the client's `id` as `customer_id`.
""",
    "clients": """\
## How to use this module

The **current** CRM surface — everything the client relationship needs, over
the same `customers` rows. It supersedes `/customer` (kept only for backward
compatibility) and is gated by the `client-management` whitelist.

Capabilities: list the book with dashboard stats, create a client, read / update
/ soft-delete one, the interaction timeline, timeline attachment upload, the
document picker, and the per-client commercial summary.

### The workflow

1. **List the book, most urgent first.** `GET /clients` sorts by follow-up
   urgency (`next_follow_up_at` ascending, nulls last; then
   `last_interaction_at` ascending, nulls first; then `created_at` descending),
   so the top row is the relationship that needs attention. Each row carries
   the derived `days_since_contact` and `overdue_follow_up` flags (computed
   server-side against the server's UTC date, so a client's browser clock
   cannot skew them) plus the commercial rollups `document_count` /
   `outstanding_amount` / `received_amount`.

   The same response carries `stats` — the six numbers for the dashboard's
   stat-card row. One call fills the whole page; do not poll each card
   separately.

   Filters: `client_status` (`prospect` / `qualified` / `active` / `dormant` /
   `churned`), `owner_username`, `industry`, `follow_up_due=true` for the
   "needs chasing" list, and `search` over name / company / email.

2. **Create or correct the master record.** `POST /clients` registers a client
   (only `first_name` and `last_name` are required); `PUT /clients/{customer_id}`
   is a partial update and `DELETE /clients/{customer_id}` soft-deletes. These
   are the same operations the legacy `/customer` module exposes — use whichever
   family your caller already targets.

3. **Pick an owner.** `GET /clients/owners` returns the usernames that already
   own at least one client, for a filter dropdown or an assignment picker.

4. **Log every contact.** `POST /clients/{customer_id}/interactions` appends to
   the timeline. `occurred_at` and `subject` are required — an interaction
   logged "sometime last week" is useless for a follow-up queue. Set
   `next_action` + `next_action_due` to schedule the follow-up; the client
   row's `next_follow_up_at` is refreshed automatically on every write, which
   is what drives the `overdue_follow_up` flag on the dashboard.

   Each entry carries `entry_type` (`note` / `meeting_report` / `call_report` /
   `milestone` / `other`), `channel` (`call` / `email` / `meeting` / `visit` /
   `message` / `other`), and `direction` (`outbound` = we initiated, `inbound`
   = client came to us). Use `GET .../interactions?entry_type=` to narrow the
   rail to one record shape.

   An entry may also carry `attendees` (free text, meaningful on a meeting
   report), `attachment_urls` (uploaded via
   `POST /clients/{customer_id}/timeline-attachments`), and `document_ids` to
   link the commercial documents it is about — the server rejects a
   `document_id` belonging to a different client with 422.

5. **Correct the record.** `PUT .../interactions/{interaction_id}` is a partial
   update. Editing a date or clearing a follow-up re-derives the client caches,
   so the dashboard badge follows the edit.

6. **Withdraw a mistake.** `DELETE .../interactions/{interaction_id}` soft-deletes
   (audit trail preserved) and re-derives the caches.

7. **Read the money side.** `GET /clients/{customer_id}/commercial-summary`
   returns every document filed against the client, newest first, plus
   `outstanding_amount` and `received_amount` across their invoices. Use
   `GET /clients/{customer_id}/documents` when you only need the picker list.
   This is the bridge to the `commercial_documents` module.

### Things that will bite

- The lifecycle stage is **not** derived from activity. `dormant` / `churned`
  are set explicitly, so a client that has gone quiet stays `active` until
  someone changes it. Use `days_since_contact` (not `client_status`) to find
  clients that have gone silent.
- `overdue_follow_up` fires when `next_follow_up_at <= today`, i.e. it is true
  *on* the due date, not the day after.
- Deleting an interaction does not delete the client — interactions are a log,
  not a dependency.
""",
    "commercial_documents": """\
## How to use this module

One row per commercial document. The type is fixed at creation and drives the
numbering scheme, so choose `doc_type` correctly — it cannot be changed later.

### Document numbers are issued by the server

Never send `doc_number`. The server claims the next value from a per-type
database counter inside the INSERT, so two concurrent creates cannot collide.
The result matches the numbers already issued by hand:

| `doc_type` | Shape | Example |
|---|---|---|
| `quotation` | `Q` + 6 digits | `Q000012` |
| `contract` | `C` + 6 digits | `C000003` |
| `invoice` | `INV-` + 6 digits | `INV-000143` |
| `receipt` | `I` + 5 digits | `I00011` |
| `nda` | `NDA-` + 6 digits | `NDA-000004` |

### The workflow

1. **Create the document with its lines in one call.**
   `POST /commercial-documents` takes the header plus an optional inline
   `lines` array. You do **not** compute money: send `quantity`, `unit_price`,
   `discount_amount` per line, and the server derives `line_total`, `subtotal`,
   `total_amount`. Amounts cross the wire as strings (Decimal), never floats —
   a float would corrupt the printed figure.

   ```json
   {
     "doc_type": "quotation",
     "customer_id": "<uuid from the customer module>",
     "title": "Brand refresh — phase 1",
     "currency": "HKD",
     "issue_date": "2026-12-09",
     "valid_until": "2027-01-08",
     "lines": [
       {"description": "Discovery workshop", "quantity": "1", "unit_price": "18000"},
       {"description": "Design sprint", "quantity": "2", "unit_price": "24000", "discount_amount": "2000"}
     ]
   }
   ```

2. **Chain it to its parent.** Set `parent_document_id` to build the engagement:
   quotation → contract → invoice → receipt. Two rules are enforced:
   - a document cannot chain to another document of its **same type**;
   - the link cannot close a cycle (the server walks up from the proposed
     parent and rejects the link if it reaches the document itself).

   Read the whole chain back with `GET /{id}/graph` (nodes + edges, with `depth`
   already computed as hop distance from the engagement root) or the one-hop
   `GET /{id}/children`.

3. **Move it through its lifecycle.** `PUT /{id}` with `status`:
   `draft` → `sent` → `accepted` (quotations) or `signed` (contracts / NDAs).
   `declined` and `void` are terminal-ish; a voided invoice reports
   `payment_status = void`.

   `PUT` is a partial update — omitted keys are untouched. **Sending `lines`
   replaces the entire line set**, so always submit the full grid, not a delta.

4. **Attach the PDF.** `POST /{id}/attachments` (multipart, field `file`) uploads
   one file and returns a chip: `{file_url, filename, file_size, content_type,
   is_active}`. Append it to the document's `file_urls` verbatim. Limits: 10 MB,
   and the extension must be one of `.pdf .png .jpg .jpeg .gif .webp .doc .docx
   .xls .xlsx`.

   **To display a file, never point the browser at `file_url`.** The bucket
   serves every object as `content-disposition: attachment` and has no CORS
   rule, so a direct URL downloads the file and pdf.js cannot read it. Use
   `GET /{id}/files/{file_index}` instead — the backend streams the bytes back
   with `Content-Disposition: inline`. `file_index` is the 0-based position in
   `file_urls` (inactive chips are skipped). Add `?download=true` for the
   explicit download button.

5. **Record money received.** `POST /{id}/payments` — **invoices only**; any
   other type returns 400. `amount` must be > 0, and `currency` must match the
   invoice's own currency (there is no FX conversion by design). Attach proof
   via `proof_file_urls` using the same chip shape.

6. **Read the money posture — never store it.** `paid_amount`,
   `balance_amount`, and `payment_status` are derived on every read:

   | `payment_status` | Meaning |
   |---|---|
   | `unpaid` | nothing lodged, not yet due |
   | `partially_paid` | some money lodged, balance remains |
   | `paid` | payments cover the total (or the total is zero) |
   | `overdue` | nothing lodged and `due_date` has passed |
   | `void` | the invoice was voided |
   | `not_applicable` | not an invoice |

   Because a zero-value invoice has no balance to chase, it reads `paid`
   immediately.

7. **Delete carefully.** `DELETE /{id}` soft-deletes, but refuses with 400 when
   live documents are still chained below it — delete or re-parent the children
   first. Deleting a quotation out from under its invoices would strand them.

### Listing and filtering

`GET /commercial-documents` returns rows plus `stats` (per-type counts,
`total_invoiced`, `total_outstanding`, `total_overdue`,
`received_this_month`). Every row already carries its derived
`payment_status`, so the invoice tab needs no second call.

Filters: `doc_type`, `status`, `customer_id`, `search` (number / title),
`overdue_only=true`.

### Things that will bite

- `due_date` cannot be earlier than `issue_date` (422).
- A 404 on `files/{index}` means the index is past the end of the active
  chips — re-read the document, the list may have changed.
- Withdrawing a payment is `DELETE /{id}/payments/{payment_id}`, scoped to that
  document: the same payment id under a different invoice's path returns 404.
""",
}



def strip_api(path: str) -> str:
    if path.startswith("/api/v1"):
        path = path[7:] or "/"
    return path


def filename_for(method: str, path: str) -> str:
    m = method.lower()
    trailing = path.endswith("/") and path != "/"
    p = path.strip("/")
    if not p:
        return f"{m}_root.md"
    name = p.replace("/", "_")
    if trailing:
        name = name + "_"
    return f"{m}_{name}.md"


def structural(p: str) -> str:
    return re.sub(r"\{[^}]+\}", "{}", p)


def _whitelist_key_from_source(src: str, endpoint):
    """Extract the whitelist key a view passes to ``require_whitelist``.

    Many routers pass a module constant (``_ENDPOINT_KEY``) or an enum member
    (``ErpEndpointEnum.CLIENT_MANAGEMENT.value``) rather than a string literal,
    so a plain regex over the source only sees a third of them. The argument
    expression is evaluated against the view's own globals to recover the
    actual key.
    """
    for match in re.finditer(r"require_whitelist\(([^)]*)\)", src):
        parts = [p.strip() for p in match.group(1).split(",")]
        if len(parts) < 3:
            continue
        expr = parts[2]
        if not expr:
            continue
        try:
            value = eval(expr, endpoint.__globals__)  # pylint: disable=eval-used
        except Exception:
            continue
        if isinstance(value, str) and value:
            return value
    return None


def dump_openapi(erp_v2: Path):
    sys.path.insert(0, str(erp_v2 / "backend"))
    from run_uvicorn import app
    from fastapi.routing import APIRoute, APIWebSocketRoute
    spec = app.openapi()
    auth_rows = []
    for r in app.routes:
        if isinstance(r, APIRoute):
            methods = sorted(m for m in r.methods if m not in ("HEAD", "OPTIONS"))
            try:
                src = inspect.getsource(r.endpoint)
            except Exception:
                src = ""
            wl = _whitelist_key_from_source(src, r.endpoint)
            needs_emp = "require_employee" in src
            needs_auth = ("require_authentication" in src) or ("require_whitelist" in src) or needs_emp
            for m in methods:
                auth_rows.append({
                    "method": m,
                    "path": r.path,
                    "whitelist": wl,
                    "employee": needs_emp,
                    "auth": needs_auth,
                    "summary": r.summary or "",
                })
        elif isinstance(r, APIWebSocketRoute):
            auth_rows.append({
                "method": "WEBSOCKET",
                "path": r.path,
                "whitelist": None,
                "employee": False,
                "auth": True,
                "summary": "",
            })
    return spec, auth_rows


def schema_type(schemas, schema, depth=0):
    if not schema or depth > 4:
        return "object"
    if "$ref" in schema:
        return schema["$ref"].split("/")[-1]
    if "anyOf" in schema:
        parts = []
        for s in schema["anyOf"]:
            if s.get("type") == "null":
                continue
            parts.append(schema_type(schemas, s, depth + 1))
        return "|".join(parts) if parts else "any"
    t = schema.get("type", "object")
    if t == "array":
        return f"array[{schema_type(schemas, schema.get('items', {}), depth + 1)}]"
    return t


def resolve_ref(schemas, ref):
    if not ref.startswith("#/components/schemas/"):
        return None
    return schemas.get(ref.split("/")[-1])


def flatten_props(schemas, schema, required=None, depth=0):
    if not schema or depth > 3:
        return []
    if "$ref" in schema:
        schema = resolve_ref(schemas, schema["$ref"]) or {}
    if "anyOf" in schema:
        for s in schema["anyOf"]:
            if s.get("type") == "null":
                continue
            return flatten_props(schemas, s, required, depth + 1)
    if schema.get("type") == "array":
        return flatten_props(schemas, schema.get("items", {}), None, depth + 1)
    props = schema.get("properties") or {}
    req = set(required or schema.get("required") or [])
    rows = []
    for name, prop in props.items():
        rows.append((
            name,
            schema_type(schemas, prop),
            "Yes" if name in req else "No",
            (prop.get("description") or "").replace("\n", " "),
        ))
    return rows


def example_from_schema(schemas, schema, depth=0):
    # Nested DTOs (e.g. ClientInteractionDTO -> linked_documents ->
    # LinkedDocumentDTO) sit around depth 5, so the old cap of 4 turned every
    # such property into a bare ``{}``. 8 covers the deepest real response
    # without risking runaway recursion on a self-referential schema.
    if not schema or depth > 8:
        return {}
    if "$ref" in schema:
        schema = resolve_ref(schemas, schema["$ref"]) or {}
    if "anyOf" in schema:
        for s in schema["anyOf"]:
            if s.get("type") != "null":
                return example_from_schema(schemas, s, depth + 1)
        return None
    if "example" in schema:
        return schema["example"]
    if "default" in schema and schema["default"] is not None:
        return schema["default"]
    t = schema.get("type")
    if t == "object" or ("properties" in schema):
        return {k: example_from_schema(schemas, v, depth + 1) for k, v in (schema.get("properties") or {}).items()}
    if t == "array":
        return [example_from_schema(schemas, schema.get("items", {}), depth + 1)]
    if t == "string":
        fmt = schema.get("format")
        if fmt == "uuid":
            return "uuid"
        if fmt == "date-time":
            return "datetime"
        if fmt == "date":
            return "date"
        if "enum" in schema:
            return schema["enum"][0]
        return "string"
    if t == "integer":
        return 0
    if t == "number":
        return 0.0
    if t == "boolean":
        return False
    return None


def lookup_auth(auth_map, method, path):
    for cand in (path, path + "/", path.rstrip("/") or "/"):
        row = auth_map.get((method, cand))
        if row:
            return row
    for (m, p), row in auth_map.items():
        if m == method and structural(p) == structural(path):
            return row
    return None


def auth_label(row):
    if row:
        if row.get("whitelist"):
            return f"`{row['whitelist']}` whitelist"
        if row.get("employee"):
            return "Authenticated employee"
        if row.get("auth"):
            return "Authenticated"
        return "Public"
    return "Authenticated"


def describe(op, method, path):
    s = (op.get("summary") or op.get("description") or "").strip()
    if s:
        return s.split("\n")[0][:160]
    return f"{method} {path}"


def render_endpoint(schemas, ep):
    method, path, op = ep["method"], ep["path"], ep["op"]
    auth_row = ep["auth_row"]
    lines = [f"# {method} {path}", ""]
    desc = describe(op, method, path)
    if auth_row and auth_row.get("whitelist"):
        lines.append(f"{desc}. Requires `{auth_row['whitelist']}` whitelist.")
    elif auth_row and not auth_row.get("auth"):
        lines.append(f"{desc}. Public endpoint (no auth).")
    else:
        lines.append(f"{desc}. Requires authentication.")
    lines.append("")

    params = op.get("parameters") or []
    path_params = [p for p in params if p.get("in") == "path"]
    query_params = [p for p in params if p.get("in") == "query"]
    if path_params:
        lines += ["**Path Parameters:**", "| Parameter | Type | Description |", "|-----------|------|-------------|"]
        for p in path_params:
            lines.append(f"| {p.get('name')} | {schema_type(schemas, p.get('schema') or {})} | {(p.get('description') or '').replace('|', '/')} |")
        lines.append("")
    if query_params:
        lines += ["**Query Parameters:**", "| Parameter | Type | Required | Description |", "|-----------|------|----------|-------------|"]
        for p in query_params:
            req = "Yes" if p.get("required") else "No"
            d = (p.get("description") or "").replace("|", "/").replace("\n", " ")
            lines.append(f"| {p.get('name')} | {schema_type(schemas, p.get('schema') or {})} | {req} | {d} |")
        lines.append("")

    rb = (op.get("requestBody") or {}).get("content") or {}
    if "application/json" in rb:
        schema = rb["application/json"].get("schema") or {}
        rows = flatten_props(schemas, schema)
        lines.append("**Request Body:**")
        if rows:
            lines += ["| Field | Type | Required | Description |", "|-------|------|----------|-------------|"]
            for name, typ, req, d in rows:
                lines.append(f"| {name} | {typ} | {req} | {d} |")
        else:
            lines.append(f"JSON body (`{schema_type(schemas, schema)}`).")
        lines.append("")
    elif "multipart/form-data" in rb:
        schema = rb["multipart/form-data"].get("schema") or {}
        rows = flatten_props(schemas, schema)
        lines.append("**Request Body:** `multipart/form-data`")
        if rows:
            lines += ["| Field | Type | Required | Description |", "|-------|------|----------|-------------|"]
            for name, typ, req, d in rows:
                lines.append(f"| {name} | {typ} | {req} | {d} |")
        lines.append("")

    responses = op.get("responses") or {}
    success = None
    for code in ("200", "201", "202", "204"):
        if code in responses:
            success = (code, responses[code])
            break
    lines.append("**Response:**")
    if success:
        code, resp = success
        if code == "204":
            lines.append("No content (`204`).")
        else:
            content = (resp or {}).get("content") or {}
            if "application/json" in content:
                schema = content["application/json"].get("schema") or {}
                lines.append("```json")
                lines.append(json.dumps(example_from_schema(schemas, schema), indent=2, default=str))
                lines.append("```")
            else:
                lines.append((resp or {}).get("description") or f"`{code}` success")
    else:
        lines.append("Success response.")
    lines.append("")

    err_lines = []
    for code, resp in sorted(responses.items()):
        if str(code).startswith(("4", "5")):
            err_lines.append(f"- `{code}` — {(resp or {}).get('description') or 'Error'}")
    if not err_lines and auth_row and auth_row.get("auth"):
        err_lines.append("- `401` — Not authenticated")
        if auth_row.get("whitelist"):
            err_lines.append(f"- `403` — No `{auth_row['whitelist']}` whitelist access")
        err_lines.append("- `404` — Not found")
    if err_lines:
        lines.append("**Errors:**")
        lines.extend(err_lines)
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_index(title, endpoints, slug=""):
    seen = set()
    eps = []
    for e in sorted(endpoints, key=lambda x: (x["path"], x["method"])):
        key = (e["method"], e["path"])
        if key in seen:
            continue
        seen.add(key)
        eps.append(e)
    prefixes = sorted({e["path"].rsplit("/", 1)[0] or e["path"] for e in eps if e["path"] not in ("/", "/health")})
    lines = [f"# {title} API", ""]
    if prefixes:
        lines.append("Base prefixes:")
        for pref in prefixes[:12]:
            lines.append(f"- `{pref if pref.startswith('/') else '/' + pref}`")
        lines.append("")
    lines.append("Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.")
    lines.append("")
    lines += ["| Method | Path | Auth | Description | File |", "|--------|------|------|-------------|------|"]
    for e in eps:
        desc = describe(e["op"], e["method"], e["path"]).replace("|", "/")
        lines.append(f"| {e['method']} | {e['path']} | {auth_label(e['auth_row'])} | {desc} | [{e['file']}]({e['file']}) |")
    lines.append("")
    note = USAGE_NOTES.get(slug)
    if note:
        lines.append(note.rstrip())
        lines.append("")
    return "\n".join(lines), eps


def generate(out_dir: Path, spec: dict, auth_rows: list):
    schemas = spec.get("components", {}).get("schemas", {})
    auth_map = {}
    for row in auth_rows:
        p = row["path"]
        if p.startswith("/api/v1"):
            p = p[7:] or "/"
        auth_map[(row["method"].upper(), p)] = row

    modules = defaultdict(list)
    titles = {}
    for full_path, methods in spec["paths"].items():
        path = strip_api(full_path)
        for method, op in methods.items():
            if method.startswith("x-") or method in ("parameters", "head", "options"):
                continue
            method_u = method.upper()
            if method_u in ("HEAD", "OPTIONS"):
                continue
            slug, title = module_for(path)
            titles[slug] = title
            modules[slug].append({
                "method": method_u,
                "path": path,
                "op": op,
                "auth_row": lookup_auth(auth_map, method_u, path),
                "file": filename_for(method_u, path),
            })

    for row in auth_rows:
        if row["method"] != "WEBSOCKET":
            continue
        path = row["path"]
        if path.startswith("/api/v1"):
            path = path[7:] or "/"
        path = path[:-1] if len(path) > 1 and path.endswith("/") else path
        slug, title = module_for(path)
        titles[slug] = title
        if any(e["method"] == "WEBSOCKET" and e["path"] == path for e in modules[slug]):
            continue
        modules[slug].append({
            "method": "WEBSOCKET",
            "path": path,
            "op": {"summary": f"WebSocket {path}"},
            "auth_row": row,
            "file": filename_for("websocket", path),
        })

    # Health endpoints (app root)
    titles["health"] = "Health"
    modules["health"] = [
        {"method": "GET", "path": "/", "op": {"summary": "API root"}, "auth_row": {"auth": False}, "file": "get_root.md"},
        {"method": "GET", "path": "/health", "op": {"summary": "Health check"}, "auth_row": {"auth": False}, "file": "get_health.md"},
    ]
    modules.pop("misc", None)

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    total = 0
    for slug in sorted(modules):
        index_md, eps = render_index(titles.get(slug, slug), modules[slug], slug)
        mod = out_dir / slug
        mod.mkdir()
        (mod / "index.md").write_text(index_md)
        for e in eps:
            if slug == "health":
                if e["path"] == "/":
                    (mod / e["file"]).write_text("# GET /\n\nAPI root status. Public endpoint (no auth).\n\n**Response:**\n```json\n{\n  \"message\": \"TadReamk ERP API\",\n  \"version\": \"1.0.0\",\n  \"status\": \"running\"\n}\n```\n")
                else:
                    (mod / e["file"]).write_text("# GET /health\n\nHealth check. Public endpoint (no auth).\n\n**Response:**\n```json\n{\n  \"status\": \"ok\"\n}\n```\n")
            else:
                (mod / e["file"]).write_text(render_endpoint(schemas, e))
            total += 1
        print(f"{slug}: {len(eps)}")
    print(f"TOTAL_MODULES {len(modules)}")
    print(f"TOTAL_ENDPOINTS {total}")
    return sorted(modules.keys())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--erp-v2", default="/Users/chenhh/projects/fullstack_erp_v2")
    ap.add_argument("--out", default="/Users/chenhh/projects/tadreamk_erp_agent/.claude.prod/api_doc")
    ap.add_argument("--openapi-json", default="")
    ap.add_argument("--auth-json", default="")
    args = ap.parse_args()
    erp = Path(args.erp_v2)
    if args.openapi_json and args.auth_json:
        spec = json.loads(Path(args.openapi_json).read_text())
        auth_rows = json.loads(Path(args.auth_json).read_text())
    else:
        spec, auth_rows = dump_openapi(erp)
    modules = generate(Path(args.out), spec, auth_rows)
    print("MODULES " + ",".join(modules))


if __name__ == "__main__":
    main()
