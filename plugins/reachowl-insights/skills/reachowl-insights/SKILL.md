---
name: reachowl-insights
description: "Start here for ReachOwl Insights: routes a request to social listening, CRM notes, pipeline stages and templates, campaign reporting, webhooks, or account setup, and reports dashboard stats. Use when the user mentions ReachOwl, asks what ReachOwl can do here, or wants their ReachOwl numbers."
license: MIT
compatibility: Requires the ReachOwl Insights MCP server (https://reachowl.com/mcp/insights).
metadata:
  author: ReachOwl
  version: "1.0.0"
  homepage: https://reachowl.com
  tags: reachowl, social-listening, crm, reporting
---

# ReachOwl Insights

ReachOwl Insights reads and organizes the user's ReachOwl data. It does not send messages, post, follow, like, or invite anyone, and it cannot start or resume outreach. If the user asks for any of those, say this plugin can't do it.

## Route the request

| The user wants to… | Skill |
|--------------------|-------|
| Connect, check, or switch their ReachOwl account | `reachowl-auth` |
| Track keywords or see what people are asking for | `social-listening` |
| See a contact's details or log a note | `crm-contacts` |
| Edit pipeline stages or saved message templates | `sales-pipeline-templates` |
| Get ReachOwl events in Slack, Zapier, n8n, or a CRM | `reachowl-webhooks` |
| See connected accounts or team members | `reachowl-accounts` |
| See how campaigns and monitors are doing | This skill, below |

## Reporting

| Tool | Purpose |
|------|---------|
| `get_analytics` | Dashboard totals: campaigns, audiences, keyword monitors, per platform |
| `get_chart_data` | Time series for campaigns and audiences |
| `list_campaigns` | Campaigns set up in the ReachOwl web app (read-only) |
| `get_campaign` | `{ id }` — one campaign's settings and status (read-only) |

Omit `team_id` unless the user names a team.

1. Run the `reachowl-auth` check if you haven't this session.
2. Call `get_analytics`, plus `get_chart_data` when the user asks about a trend.
3. Report only numbers the API returned, with the period they cover.

Campaigns are created, changed, and paused in the ReachOwl web app, not here.
