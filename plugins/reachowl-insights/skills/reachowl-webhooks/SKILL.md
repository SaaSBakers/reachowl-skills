---
name: reachowl-webhooks
description: "Send ReachOwl events to other apps with webhooks, such as new keyword-monitor posts and contact replies. Use when the user wants notifications in Slack, a CRM, Zapier, Make, n8n, or their own server when something happens in ReachOwl, or wants to list, test, change, or remove webhooks."
license: MIT
compatibility: Requires the ReachOwl Insights MCP server (https://reachowl.com/mcp/insights).
metadata:
  author: ReachOwl
  version: "1.0.0"
  homepage: https://reachowl.com
  tags: reachowl, webhooks, integrations, zapier, n8n, notifications
---

# ReachOwl Webhooks

## Before you start

- Run the `reachowl-auth` check if you haven't this session.

## MCP tools

| Tool | Purpose |
|------|---------|
| `list_events` | Event catalog — the only source of valid event ids/slugs |
| `list_webhooks` | Existing webhooks (secrets hidden) |
| `create_webhook` | `{ url, events, scopes?, signing_enabled?, id? }` |
| `update_webhook` | `{ id, url?, events?, scopes? }` |
| `delete_webhook` | `{ id }` |
| `test_webhook` | `{ id }` — send sample payloads to the user's own URL |
| `list_webhook_logs` | `{ id, limit? }` — recent delivery attempts |
| `rotate_webhook_secret` | `{ id }` — returns a new signing secret once |

## Workflow

1. `list_events` and pick the events the user wants.
2. `create_webhook { url, events }`. Use `scopes: { mention_id }` or `scopes: { campaign_id }` to limit delivery to one monitor or campaign.
3. `test_webhook { id }`, then check `list_webhook_logs { id }`.

Useful events (check `list_events` for the current list):

- `keyword-monitor-found-a-post`
- `contact-reply-to-your-message`

## keyword-monitor-found-a-post

- Fires once per scan that stores new posts, with at most **2** posts in `posts[]` (`new_posts` gives the full count).
- Payload: `{ event, mention: { id, name, type, keywords }, new_posts, posts: [{ id, url, text, … }] }`.
- Use `list_mention_posts` to fetch the rest.

## Rules

- Only send webhooks to URLs the user controls or names.
- Show a new signing secret once and tell the user to store it; don't repeat it later.
- Confirm before `delete_webhook`.

## Example

```
User: Send new keyword-monitor posts to https://hooks.example.com/reachowl
→ list_events
→ create_webhook { url: "https://hooks.example.com/reachowl", events: ["keyword-monitor-found-a-post"] }
→ test_webhook { id: 31 }
```
