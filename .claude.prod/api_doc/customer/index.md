# Customer API

Base prefixes:
- `/customer`
- `/customer-testimonial`
- `/customer-testimonial/public`
- `/customer-testimonial/public/{token}`
- `/customer-testimonial/{testimonial_id}`

Authentication: See per-endpoint docs. Most endpoints require JWT (`Authorization: Bearer <token>`). Some require an endpoint whitelist.

| Method | Path | Auth | Description | File |
|--------|------|------|-------------|------|
| GET | /customer | `customer-management` whitelist | List Customers | [get_customer.md](get_customer.md) |
| POST | /customer | `customer-management` whitelist | Create Customer | [post_customer.md](post_customer.md) |
| GET | /customer-testimonial | Public | List Testimonials | [get_customer-testimonial.md](get_customer-testimonial.md) |
| POST | /customer-testimonial | Public | Create New Testimonial | [post_customer-testimonial.md](post_customer-testimonial.md) |
| GET | /customer-testimonial/count | Public | Get Testimonials Count | [get_customer-testimonial_count.md](get_customer-testimonial_count.md) |
| GET | /customer-testimonial/public/{token} | Public | Get Public Form | [get_customer-testimonial_public_{token}.md](get_customer-testimonial_public_{token}.md) |
| POST | /customer-testimonial/public/{token}/image | Public | Upload Public Image | [post_customer-testimonial_public_{token}_image.md](post_customer-testimonial_public_{token}_image.md) |
| POST | /customer-testimonial/public/{token}/submit | Public | Submit Public Testimonial | [post_customer-testimonial_public_{token}_submit.md](post_customer-testimonial_public_{token}_submit.md) |
| DELETE | /customer-testimonial/{testimonial_id} | Public | Delete Testimonial | [delete_customer-testimonial_{testimonial_id}.md](delete_customer-testimonial_{testimonial_id}.md) |
| GET | /customer-testimonial/{testimonial_id} | Public | Get Testimonial | [get_customer-testimonial_{testimonial_id}.md](get_customer-testimonial_{testimonial_id}.md) |
| POST | /customer-testimonial/{testimonial_id}/rotate-token | Public | Rotate Token | [post_customer-testimonial_{testimonial_id}_rotate-token.md](post_customer-testimonial_{testimonial_id}_rotate-token.md) |
| DELETE | /customer/{customer_id} | `customer-management` whitelist | Soft Delete Customer | [delete_customer_{customer_id}.md](delete_customer_{customer_id}.md) |
| GET | /customer/{customer_id} | `customer-management` whitelist | Get Customer | [get_customer_{customer_id}.md](get_customer_{customer_id}.md) |
| PUT | /customer/{customer_id} | `customer-management` whitelist | Update Customer | [put_customer_{customer_id}.md](put_customer_{customer_id}.md) |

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
