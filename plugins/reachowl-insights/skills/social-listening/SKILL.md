---
name: social-listening
description: "Social listening with ReachOwl keyword monitors: track keywords across Facebook groups, Instagram, Reddit (subreddits), and Quora, and review and summarize the posts found. Use when the user wants brand monitoring, keyword alerts, market research on what people ask for, to discover relevant discussions, or to see posts a monitor found."
license: MIT
compatibility: Requires the ReachOwl Insights MCP server (https://reachowl.com/mcp/insights). Facebook group and Instagram monitors need an account connected in ReachOwl.
metadata:
  author: ReachOwl
  version: "1.0.0"
  homepage: https://reachowl.com
  tags: reachowl, social-listening, keyword-monitoring, brand-monitoring, reddit, quora
---

# Social Listening & Keyword Monitoring (ReachOwl)

## Before you start

- Run the `reachowl-auth` check if you haven't this session.

## MCP tools

| Tool | Purpose |
|------|---------|
| `list_mentions` | List monitors (omit `team_id`) |
| `get_mention` | `{ id }` |
| `create_or_update_mention` | `{ body }` — create (no `id`) or update (with `id`) |
| `delete_mention` | `{ id }` |
| `list_mention_posts` | `{ mention_id, page? }` — posts the monitor found |
| `delete_mention_post` | `{ id }` — remove one found post |
| `list_groups` | `{ search?, page?, limit? }` — Facebook groups the user's connected account is in (ids for `groups`) |
| `list_app_states` | Connected accounts (for `executor_id`) |

## Create a monitor

Body fields:

| Field | Notes |
|-------|-------|
| `team_id` | Required on create (from `get_user`) |
| `type` | `facebook_groups` · `instagram` · `subreddits` · `quora` |
| `keywords` | Array of phrases, e.g. `["looking for a realtor", "recommend an agent"]` |
| `name` | Label shown in the app |
| `status` | `1` on, `0` off |
| `groups` | `facebook_groups` only: ReachOwl group ids from `list_groups` |
| `executor_id` | `facebook_groups` / `instagram`: the connected account whose feed is read (`list_app_states`). Reddit and Quora are read server-side; leave it out |

```json
{
  "body": {
    "team_id": 7715,
    "type": "subreddits",
    "name": "Realtor requests",
    "keywords": ["looking for a realtor", "recommend an agent"],
    "status": 1
  }
}
```

Disable or edit: `create_or_update_mention { body: { id: 12, status: 0 } }`.

## Review results

1. `list_mention_posts { mention_id }` — each post has its `url`, `text`, and author details when available.
2. Summarize themes: what people ask for, the words they use, how often, and which communities are most active.
3. Remove noise with `delete_mention_post { id }`.

## Rules

- This plugin reads posts; it does not reply, message, or contact anyone. If the user wants to respond to a post, they do it themselves on the platform, following that community's rules.
- Use found posts for research and summaries. Don't compile lists of people's names, profiles, or contact details from them, and don't look up anyone's email address or phone number.
- Quote post text only as much as the summary needs.

## Next steps

- Get new posts in Slack or another tool: `reachowl-webhooks` with event `keyword-monitor-found-a-post`.

## Tips

- Use phrases people write when they have a need ("anyone know a…", "looking for…") rather than just a brand name.
- Monitors run periodically, so new ones take time to return posts.
