# ReachOwl Insights for ChatGPT

Sources for the ChatGPT plugin ZIP. It packages the same 7 skills as [`plugins/reachowl-insights`](../plugins/reachowl-insights/README.md) and connects to `https://reachowl.com/mcp/insights`.

| File | Purpose |
|------|---------|
| `plugin.json` | Manifest, listing text, and the 5 + 3 review test cases |
| `oauth.json` | Sign-in settings that `build.py` writes into `mcp.json` |
| `skills-overrides/` | ChatGPT versions of skills that differ from the Claude plugin (sign-in) |
| `build.py` | Checks OpenAI's limits and builds the ZIP |
| `REVIEW-ANNOTATIONS.md` | Each tool's annotation values with the justification, to paste into the review form |

## Build

```bash
python3 openai-plugin/build.py           # final ZIP; needs oauth.json filled in
python3 openai-plugin/build.py --draft   # test ZIP with empty sign-in settings
```

Output goes to `openai-plugin/dist/` (ignored by Git).

## Before the final build

1. ReachOwl needs an OAuth 2.1 server, and `https://reachowl.com/mcp/insights` must accept its access tokens. ChatGPT doesn't accept API tokens or custom headers for public plugins.
2. Fill in `oauth.json`: `authorizationUrl`, `tokenUrl`, and the `clientId` registered for ChatGPT. Use the redirect URL OpenAI shows when you connect the server.
3. Add the demo recording URL and the reviewer login in the dashboard, not in these files.

## Upload

platform.openai.com/plugins → Upload new or existing plugin → Upload plugin → choose the ZIP. Then connect the MCP server, verify the domain at `https://reachowl.com/.well-known/openai-apps-challenge`, fill in the review details, and submit.

## Keeping it in sync

- Skill changes: edit `plugins/reachowl-insights/skills/`, or the override here, then rebuild.
- Tool annotations live in reachowl-mcp `src/annotations.ts`. Regenerate the table with `node scripts/export-annotations.mjs directory > ../reachowl-skills/openai-plugin/REVIEW-ANNOTATIONS.md` from reachowl-mcp.
