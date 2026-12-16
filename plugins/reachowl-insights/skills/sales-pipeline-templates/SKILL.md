---
name: sales-pipeline-templates
description: "Manage the ReachOwl sales pipeline (CRM stages) and saved message templates. Use when the user wants to add, rename, reorder, or delete pipeline stages, or write, save, or update message templates tied to a stage."
license: MIT
compatibility: Requires the ReachOwl Insights MCP server (https://reachowl.com/mcp/insights).
metadata:
  author: ReachOwl
  version: "1.0.0"
  homepage: https://reachowl.com
  tags: reachowl, crm, sales-pipeline, message-templates
---

# Sales Pipeline Stages & Message Templates (ReachOwl)

## Before you start

- Run the `reachowl-auth` check if you haven't this session.

## MCP tools

| Tool | Purpose |
|------|---------|
| `list_stages` | All stages |
| `get_stage` | `{ id }` |
| `create_or_update_stage` | `{ body: { name, id?, order? } }` |
| `reorder_stages` | `{ stages: [{ id, order }, …] }` |
| `delete_stage` | `{ id }` |
| `list_message_templates` | All templates |
| `upsert_message_template` | `{ body: { message, stage_id, image?, id? } }` |
| `delete_message_template` | `{ id }` |

Saving a template stores text in ReachOwl; it sends nothing.

## Workflow

1. `list_stages` before anything else — templates need a real `stage_id`.
2. Create missing stages with `create_or_update_stage { body: { name } }`.
3. Save templates with `upsert_message_template`. Placeholders: `{{name}}`, `{{first_name}}`.
4. Reorder with explicit pairs: `reorder_stages { stages: [{ id: 3, order: 1 }, { id: 5, order: 2 }] }`.

## Writing templates

- Write for people already in a conversation with the user: replies, follow-ups after someone showed interest, booking a call.
- Be honest about who is writing and why. No fake urgency, made-up claims, or pretending to be a friend.
- If a template could be the first message someone receives from the user, end it with an easy way out, such as "Reply STOP and I won't message you again."

## Example

```
User: Add an "Interested" stage with a follow-up template
→ list_stages
→ create_or_update_stage { body: { name: "Interested" } }        // → id 9
→ upsert_message_template { body: { stage_id: 9, message: "Hi {{first_name}}, thanks for getting back to me! When's a good time for a quick call?" } }
```

## Rules

- Confirm before `delete_stage`; templates and contacts may reference it.
