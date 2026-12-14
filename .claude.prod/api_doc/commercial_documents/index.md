# Commercial Documents API

Base prefixes:
- `/commercial-documents`
- `/commercial-documents/{document_id}`
- `/commercial-documents/{document_id}/files`
- `/commercial-documents/{document_id}/payments`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /commercial-documents | `commercial-documents` whitelist | List Documents | [get_commercial-documents.md](get_commercial-documents.md) |
| POST | /commercial-documents | `commercial-documents` whitelist | Create Document | [post_commercial-documents.md](post_commercial-documents.md) |
| DELETE | /commercial-documents/{document_id} | `commercial-documents` whitelist | Delete Document | [delete_commercial-documents_{document_id}.md](delete_commercial-documents_{document_id}.md) |
| GET | /commercial-documents/{document_id} | `commercial-documents` whitelist | Get Document | [get_commercial-documents_{document_id}.md](get_commercial-documents_{document_id}.md) |
| PUT | /commercial-documents/{document_id} | `commercial-documents` whitelist | Update Document | [put_commercial-documents_{document_id}.md](put_commercial-documents_{document_id}.md) |
| POST | /commercial-documents/{document_id}/attachments | `commercial-documents` whitelist | Upload Attachment | [post_commercial-documents_{document_id}_attachments.md](post_commercial-documents_{document_id}_attachments.md) |
| GET | /commercial-documents/{document_id}/children | `commercial-documents` whitelist | List Children | [get_commercial-documents_{document_id}_children.md](get_commercial-documents_{document_id}_children.md) |
| GET | /commercial-documents/{document_id}/files/{file_index} | `commercial-documents` whitelist | Stream Document File | [get_commercial-documents_{document_id}_files_{file_index}.md](get_commercial-documents_{document_id}_files_{file_index}.md) |
| GET | /commercial-documents/{document_id}/graph | `commercial-documents` whitelist | Get Document Graph | [get_commercial-documents_{document_id}_graph.md](get_commercial-documents_{document_id}_graph.md) |
| POST | /commercial-documents/{document_id}/payments | `commercial-documents` whitelist | Record Payment | [post_commercial-documents_{document_id}_payments.md](post_commercial-documents_{document_id}_payments.md) |
| DELETE | /commercial-documents/{document_id}/payments/{payment_id} | `commercial-documents` whitelist | Delete Payment | [delete_commercial-documents_{document_id}_payments_{payment_id}.md](delete_commercial-documents_{document_id}_payments_{payment_id}.md) |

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
