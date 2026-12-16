# ReachOwl Insights

Social listening and CRM for [ReachOwl](https://reachowl.com) in Claude.

- **Social listening:** keyword monitors across Facebook groups, Instagram, Reddit, and Quora, with summaries of what people are asking for.
- **CRM:** look up contacts in your ReachOwl campaigns and keep notes on them.
- **Pipeline:** manage stages and saved message templates.
- **Reporting:** campaign and monitor stats from your ReachOwl dashboard.
- **Webhooks:** send new posts and replies to Slack, Zapier, Make, n8n, or your own server.

ReachOwl Insights reads and organizes your data. It does not send messages, post, follow, like, or invite anyone, and it cannot start or resume campaigns.

```
"What are people in my monitored subreddits asking about this week?"
"Add a note to Ali's contact: replied yes, wants pricing."
"Send new keyword-monitor posts to my Slack webhook."
```

## Setup

Install in Claude Code:

```
/plugin install reachowl-insights --marketplace SaaSBakers/reachowl-skills
```

You need:

1. A [ReachOwl](https://reachowl.com) account. Facebook group and Instagram monitors also need that account connected in ReachOwl; Reddit and Quora monitors don't.
2. Your **ReachOwl API token** (looks like `123|abc…`), from the ReachOwl web app under **ReachOwl MCP Tool**. Claude asks for it when you enable the plugin. You can also leave it empty and paste it in chat later.

The plugin connects to the ReachOwl Insights MCP server at `https://reachowl.com/mcp/insights`, which offers only the tools listed below.

Check it works: ask **"Check my ReachOwl connection."**

## Skills

| Skill | Purpose |
|-------|---------|
| `reachowl-insights` | Start here; routes requests and reports dashboard stats |
| `reachowl-auth` | Connect and verify your ReachOwl account |
| `social-listening` | Keyword monitors and the posts they find |
| `crm-contacts` | Contact details and notes |
| `sales-pipeline-templates` | Pipeline stages and message templates |
| `reachowl-webhooks` | Send ReachOwl events to other apps |
| `reachowl-accounts` | Connected accounts and team members (read-only) |

## MCP tools

Account: `set_token`, `clear_token`, `auth_status`, `get_user`, `list_teams`, `list_team_members`, `list_app_states`, `get_app_state`.
Reporting: `get_analytics`, `get_chart_data`, `list_campaigns`, `get_campaign`.
CRM: `list_contacts`, `get_contact`, `add_contact_note`, `delete_note`.
Listening: `list_mentions`, `get_mention`, `create_or_update_mention`, `delete_mention`, `list_mention_posts`, `delete_mention_post`, `list_groups`.
Pipeline: `list_stages`, `get_stage`, `create_or_update_stage`, `reorder_stages`, `delete_stage`, `list_message_templates`, `upsert_message_template`, `delete_message_template`.
Webhooks: `list_events`, `list_webhooks`, `create_webhook`, `update_webhook`, `delete_webhook`, `test_webhook`, `list_webhook_logs`, `rotate_webhook_secret`.

## Data sources, legal basis, and opting out

**Where the data comes from.** This plugin shows two kinds of data about people:

- **Posts found by keyword monitors:** the text, link, and author name and profile link of posts that match the user's keywords. They come from public Reddit and Quora pages, and from Facebook groups and Instagram content that the ReachOwl customer's own connected account can already see.
- **CRM contacts:** people a ReachOwl customer added to their own ReachOwl account in the ReachOwl web app, with the fields that customer stored.

The plugin does not look up, scrape, or enrich anyone's email address or phone number, and it cannot add contacts.

**Legal basis.** ReachOwl (SaaS Bakers) processes this data on behalf of its customers, who decide what to monitor and whom to keep in their CRM. For people in the EEA and UK, the basis is legitimate interest (GDPR Art. 6(1)(f)): reviewing posts that people chose to publish where the customer can already read them, and keeping business records of the customer's own contacts. More detail is in the [ReachOwl privacy policy](https://reachowl.com/privacy-policy).

**How to opt out.** If you appear in a ReachOwl customer's monitor results or contacts and want to be removed, e-mail **support@reachowl.com** with the subject "Remove my data" and a link to your profile or post. We delete the matching posts and contact records from ReachOwl and tell you when it's done.

## Privacy

- Your token is stored as a sensitive plugin setting and sent only to `reachowl.com`. Skills never print it.
- [Privacy policy](https://reachowl.com/privacy-policy)

## License

[MIT](LICENSE)
