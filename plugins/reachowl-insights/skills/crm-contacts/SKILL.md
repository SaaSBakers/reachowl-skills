---
name: crm-contacts
description: "CRM contacts and notes in ReachOwl: look up the contacts in the user's ReachOwl campaigns and add or delete notes on them. Use when the user asks about a contact's details or conversation history, wants to log a note like 'replied yes', or wants to check what is recorded about someone."
license: MIT
compatibility: Requires the ReachOwl Insights MCP server (https://reachowl.com/mcp/insights).
metadata:
  author: ReachOwl
  version: "1.0.0"
  homepage: https://reachowl.com
  tags: reachowl, crm, contacts, notes
---

# CRM Contacts & Notes (ReachOwl)

## Before you start

- Run the `reachowl-auth` check if you haven't this session.

## MCP tools

| Tool | Purpose |
|------|---------|
| `list_contacts` | `{ campaign_id?, page? }` — omit `team_id` |
| `get_contact` | `{ id }` — detail including notes |
| `add_contact_note` | `{ contact_id, content, id? }` — pass `id` to edit an existing note |
| `delete_note` | `{ id }` — note id |
| `list_campaigns` | Find a `campaign_id` |

## Workflow

1. Scope to one campaign with `list_contacts { campaign_id }` whenever you know it (find it with `list_campaigns`).
2. Use `get_contact { id }` for the full record and existing notes.
3. Log outcomes with `add_contact_note { contact_id, content }`.

These tools read contacts and keep notes. Contacts are added in the ReachOwl web app, not here.

## Rules

- Report only fields the API returned; don't invent emails, phones, or statuses.
- Show the contacts the user needs for the task at hand rather than exporting whole lists.
- If a note says someone asked not to be contacted or to be removed, say so plainly when that contact comes up, and point the user to delete them in the ReachOwl web app.
- Keep notes factual and about the business conversation.

## Example

```
User: Note that Ali in campaign 18312 replied yes
→ list_contacts { campaign_id: 18312 }
→ get_contact { id: 456 }
→ add_contact_note { contact_id: 456, content: "Replied yes — wants pricing" }
```
