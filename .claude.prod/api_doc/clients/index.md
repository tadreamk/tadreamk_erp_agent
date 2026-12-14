# Clients API

Base prefixes:
- `/clients`
- `/clients/{customer_id}`
- `/clients/{customer_id}/interactions`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /clients | `client-management` whitelist | List Clients | [get_clients.md](get_clients.md) |
| POST | /clients | `client-management` whitelist | Create Client | [post_clients.md](post_clients.md) |
| GET | /clients/owners | `client-management` whitelist | List Owner Usernames | [get_clients_owners.md](get_clients_owners.md) |
| DELETE | /clients/{customer_id} | `client-management` whitelist | Delete Client | [delete_clients_{customer_id}.md](delete_clients_{customer_id}.md) |
| GET | /clients/{customer_id} | `client-management` whitelist | Get Client | [get_clients_{customer_id}.md](get_clients_{customer_id}.md) |
| PUT | /clients/{customer_id} | `client-management` whitelist | Update Client | [put_clients_{customer_id}.md](put_clients_{customer_id}.md) |
| GET | /clients/{customer_id}/commercial-summary | `client-management` whitelist | Get Commercial Summary | [get_clients_{customer_id}_commercial-summary.md](get_clients_{customer_id}_commercial-summary.md) |
| GET | /clients/{customer_id}/documents | `client-management` whitelist | List Client Documents | [get_clients_{customer_id}_documents.md](get_clients_{customer_id}_documents.md) |
| GET | /clients/{customer_id}/interactions | `client-management` whitelist | List Interactions | [get_clients_{customer_id}_interactions.md](get_clients_{customer_id}_interactions.md) |
| POST | /clients/{customer_id}/interactions | `client-management` whitelist | Create Interaction | [post_clients_{customer_id}_interactions.md](post_clients_{customer_id}_interactions.md) |
| DELETE | /clients/{customer_id}/interactions/{interaction_id} | `client-management` whitelist | Delete Interaction | [delete_clients_{customer_id}_interactions_{interaction_id}.md](delete_clients_{customer_id}_interactions_{interaction_id}.md) |
| PUT | /clients/{customer_id}/interactions/{interaction_id} | `client-management` whitelist | Update Interaction | [put_clients_{customer_id}_interactions_{interaction_id}.md](put_clients_{customer_id}_interactions_{interaction_id}.md) |
| POST | /clients/{customer_id}/timeline-attachments | `client-management` whitelist | Upload Timeline Attachment | [post_clients_{customer_id}_timeline-attachments.md](post_clients_{customer_id}_timeline-attachments.md) |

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
