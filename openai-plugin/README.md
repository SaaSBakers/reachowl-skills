# ReachOwl Insights for ChatGPT

Sources for the ChatGPT plugin ZIP. It packages the same 7 skills as [`plugins/reachowl-insights`](../plugins/reachowl-insights/README.md) and connects to `https://reachowl.com/mcp/chatgpt`: the same tools as the Claude plugin's `/mcp/insights`, minus `set_token` and `clear_token`, because ChatGPT signs in with OAuth.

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

1. Sign-in is the OAuth server built into reachowl-mcp (`src/oauth.ts`, see its README). It's already filled in in `oauth.json`: `https://reachowl.com/mcp/oauth/authorize`, `https://reachowl.com/mcp/oauth/token`, client ID `chatgpt`. Deploy reachowl-mcp before uploading.
2. The redirect URL OpenAI shows when you connect the server must be on `chatgpt.com`, `chat.openai.com` or `platform.openai.com`, or be listed in reachowl-mcp's `OAUTH_REDIRECT_URIS`.
3. Add the demo recording URL and the reviewer login in the dashboard, not in these files.

## Upload

platform.openai.com/plugins → Upload new or existing plugin → Upload plugin → choose the ZIP. Then connect the MCP server, verify the domain at `https://reachowl.com/.well-known/openai-apps-challenge`, fill in the review details, and submit.

## Keeping it in sync

- Skill changes: edit `plugins/reachowl-insights/skills/`, or the override here, then rebuild.
- Tool annotations live in reachowl-mcp `src/annotations.ts`. Regenerate the table with `node scripts/export-annotations.mjs chatgpt > ../reachowl-skills/openai-plugin/REVIEW-ANNOTATIONS.md` from reachowl-mcp.
