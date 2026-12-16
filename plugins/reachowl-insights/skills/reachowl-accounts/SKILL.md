---
name: reachowl-accounts
description: "See which social accounts are connected to ReachOwl and who is on the ReachOwl team. Use when the user asks which accounts a keyword monitor can use, why an account isn't available, or who is on their team."
license: MIT
compatibility: Requires the ReachOwl Insights MCP server (https://reachowl.com/mcp/insights).
metadata:
  author: ReachOwl
  version: "1.0.0"
  homepage: https://reachowl.com
  tags: reachowl, connected-accounts, team
---

# ReachOwl Connected Accounts & Team

## Before you start

- Run the `reachowl-auth` check if you haven't this session.

## MCP tools (all read-only)

| Tool | Purpose |
|------|---------|
| `list_app_states` | Connected social accounts. Their `id` is the `executor_id` a Facebook group or Instagram keyword monitor reads with |
| `get_app_state` | `{ id }` |
| `list_teams` | `team_id` + teams |
| `list_team_members` | Members and roles |

## Rules

- Accounts are connected, disconnected, and team members are added or removed in the ReachOwl web app, not here. Send the user there for those.
- Match the account's platform to the monitor type: a Facebook account for `facebook_groups`, an Instagram account for `instagram`.

## Example

```
User: Which account can watch my Facebook groups?
→ list_app_states
→ "Your Facebook account 'Ali Khan' (id 3807) can read your groups."
```
