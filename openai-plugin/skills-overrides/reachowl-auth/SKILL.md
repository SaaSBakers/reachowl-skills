---
name: reachowl-auth
description: "Check that the user's ReachOwl account is connected to ReachOwl Insights and which account and team it is. Use when setting up ReachOwl, when a ReachOwl tool reports a missing or invalid sign-in, or when the user wants to know which ReachOwl account is connected."
---

# ReachOwl Auth

Every other ReachOwl Insights skill needs a signed-in ReachOwl account. Run this check first.

## How sign-in works

- The user signs in with their ReachOwl account when they connect ReachOwl Insights. There is nothing to paste.
- To switch accounts, the user disconnects and reconnects ReachOwl Insights in their settings and signs in with the other account.

## MCP tools

| Tool | Purpose |
|------|---------|
| `auth_status` | Is the user signed in? (`has_token`; does not call the API) |
| `get_user` | Returns the ReachOwl user, default `team_id`, and `teams` |
| `list_teams` | Teams the user belongs to |

## Workflow

1. Call `auth_status`.
2. If `has_token` is false, ask the user to reconnect ReachOwl Insights and sign in, then stop.
3. Call `get_user`. Tell the user which account and team are connected and keep `team_id` for later calls.
4. If `get_user` returns 401, the sign-in has expired or was revoked: ask the user to reconnect.

## Rules

- Never ask for the user's ReachOwl password or for a token in chat.
- Never show tokens or session ids.
