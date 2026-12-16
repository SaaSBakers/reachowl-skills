---
name: reachowl-auth
description: "Connect and verify a ReachOwl account in ReachOwl Insights using the user's ReachOwl API token. Use when setting up ReachOwl, when a ReachOwl tool reports a missing or invalid token, when the user pastes a ReachOwl token, or wants to switch accounts or log out."
license: MIT
compatibility: Requires the ReachOwl Insights MCP server (https://reachowl.com/mcp/insights).
metadata:
  author: ReachOwl
  version: "1.0.0"
  homepage: https://reachowl.com
  tags: reachowl, authentication, mcp, setup
---

# ReachOwl Auth

Every other ReachOwl Insights skill needs a verified token. Run this check first.

Tool names below are the bare MCP names; your client may prefix them (for example `mcp__reachowl-insights__get_user`).

## The token

- A ReachOwl API token looks like `123|abcDEF…` (digits, a pipe, then a random string).
- The user finds it in the ReachOwl web app under **ReachOwl MCP Tool**. The plugin asks for it when it's enabled.
- Being "connected" in Claude is **not** a ReachOwl login. The token is what identifies the account.

## MCP tools

| Tool | Purpose |
|------|---------|
| `auth_status` | Is a token available? (`has_token`; does not call the API) |
| `set_token` | Store a token for this session: `{ token }` |
| `get_user` | Validate the token; returns the user, default `team_id`, and `teams` |
| `list_teams` | Teams the user belongs to |
| `clear_token` | Remove the token from this session |

## Workflow

1. Call `auth_status`.
2. If `has_token` is true (the token came from the plugin setting), go to step 4.
3. If false, ask the user for their ReachOwl API token and call `set_token { token }`.
4. Call `get_user`. Tell the user which account and team are connected and keep `team_id` for later calls.
5. If `get_user` returns 401, the token is wrong or revoked: ask for a new one and repeat from step 3.
6. To switch accounts or log out: `clear_token`, then start again.

## Rules

- Never echo the full token back in chat; refer to it as `123|…`.
- Reject values that are not `digits|…` (OAuth or JWT strings will not work).
- Never ask for the user's ReachOwl password.
