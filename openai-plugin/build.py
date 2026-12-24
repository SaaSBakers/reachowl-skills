#!/usr/bin/env python3
"""Build the ChatGPT plugin ZIP for ReachOwl Insights.

    python3 openai-plugin/build.py            # final build; needs oauth.json filled in
    python3 openai-plugin/build.py --draft    # test build with empty sign-in settings

Skills come from plugins/reachowl-insights/skills, with files in skills-overrides
replacing the matching skill. Output: openai-plugin/dist/<name>-<version>[-draft].zip
"""
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
SKILLS_SRC = REPO / "plugins" / "reachowl-insights" / "skills"
OVERRIDES = HERE / "skills-overrides"
ICON = REPO / "plugins" / "reachowl-insights" / ".claude-plugin" / "icon.png"
DIST = HERE / "dist"

CATEGORIES = {
    "Productivity", "Creativity", "Developer Tools", "Business & Operations", "Data & Analytics",
    "Communication", "Education & Research", "Security", "Finance", "Healthcare", "Travel",
    "Entertainment", "Other",
}

errors: list[str] = []


def check(ok: bool, message: str) -> None:
    if not ok:
        errors.append(message)


def one_line(value: str) -> bool:
    return "\n" not in value and "\r" not in value


def https(value: str) -> bool:
    return value.startswith("https://") and "#" not in value and "@" not in value.split("/")[2]


def check_manifest(manifest: dict) -> None:
    name = manifest.get("name", "")
    check(bool(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", name)), f"name {name!r}: 1-64 chars, letters, digits, _ or -")
    check(bool(re.fullmatch(r"\d+\.\d+\.\d+([-+][0-9A-Za-z.-]+)?", manifest.get("version", ""))), "version must be semver")
    check(0 < len(manifest.get("description", "")) <= 1024, "description: 1-1024 chars")
    check(len(manifest.get("keywords", [])) <= 25, "keywords: at most 25")
    ui = manifest["extensions"]["com.openai"]["interface"]
    for key, limit in (("displayName", 30), ("shortDescription", 30), ("developerName", 80)):
        value = ui.get(key, "")
        check(0 < len(value) <= limit and one_line(value), f"interface.{key}: 1-{limit} chars, one line (now {len(value)})")
    check(0 < len(ui.get("longDescription", "")) <= 4000, "interface.longDescription: 1-4000 chars")
    check(ui.get("category") in CATEGORIES, f"interface.category must be one of {sorted(CATEGORIES)}")
    caps = ui.get("capabilities", [])
    check(len(caps) <= 20 and all(0 < len(c) <= 120 and one_line(c) for c in caps), "capabilities: at most 20, each 1-120 chars")
    prompts = ui.get("defaultPrompt", [])
    check(len(prompts) <= 3 and len(set(prompts)) == len(prompts), "defaultPrompt: at most 3, unique")
    check(all(0 < len(p) <= 128 and one_line(p) and "@" not in p for p in prompts), "defaultPrompt: each 1-128 chars, one line, no @mention")
    for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        value = ui.get(key, "")
        check(https(value) and len(value) <= 1024, f"interface.{key}: required HTTPS URL")
    for key in ("composerIcon", "logo"):
        check(ui.get(key, "").startswith("./"), f"interface.{key}: path starting with ./")
    cases = manifest["extensions"]["com.openai"].get("review", {}).get("test_cases", {})
    check(len(cases.get("positive", [])) >= 5, "review: needs 5 positive test cases")
    check(len(cases.get("negative", [])) >= 3, "review: needs 3 negative test cases")
    for case in cases.get("positive", []):
        check(all(case.get(k) for k in ("description", "prompt", "tools_triggered", "expected_behavior")),
              f"positive test case {case.get('prompt', '?')!r}: needs description, prompt, tools_triggered, expected_behavior")
        check(all(isinstance(case.get(k, ""), str) for k in ("description", "prompt", "tools_triggered", "expected_behavior")),
              f"positive test case {case.get('prompt', '?')!r}: every field must be a string (tools_triggered as \"tool_a, tool_b\")")


def mcp_json(oauth: dict, draft: bool) -> dict:
    missing = [k for k in ("authorizationUrl", "tokenUrl", "clientId") if not oauth.get(k)]
    if missing and not draft:
        errors.append(f"oauth.json: fill in {', '.join(missing)} (or build with --draft)")
    for key in ("mcpUrl", "authorizationUrl", "tokenUrl"):
        if oauth.get(key):
            check(https(oauth[key]), f"oauth.json {key}: must be an HTTPS URL")
    client = {"mode": "provided", "clientId": oauth.get("clientId", "")}
    if oauth.get("tokenEndpointAuthMethod"):
        client["tokenEndpointAuthMethod"] = oauth["tokenEndpointAuthMethod"]
    auth = {
        "type": "oauth",
        "authorizationUrl": oauth.get("authorizationUrl", ""),
        "tokenUrl": oauth.get("tokenUrl", ""),
        "client": client,
        "baseScopes": oauth.get("baseScopes", []),
    }
    return {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
        "mcpServers": {
            "reachowl-insights": {
                "type": "streamable-http",
                "url": oauth["mcpUrl"],
                "extensions": {"com.openai": {"auth": auth}},
            }
        },
    }


def skill_text(path: Path, plugin_name: str) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        errors.append(f"{path}: frontmatter must open and close with ---")
        return "", ""
    front, body = match.groups()
    fields = {}
    for line in front.splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    name = fields.get("name", "")
    description = fields.get("description", "").strip('"')
    check(bool(name), f"{path}: name missing")
    check(0 < len(description) <= 1024, f"{path}: description 1-1024 chars")
    check(len(f"{plugin_name}:{name}") <= 64, f"{path}: plugin:skill name over 64 chars")
    check(bool(body.strip()), f"{path}: body is empty")
    check("Claude" not in body, f"{path}: mentions Claude; add an override in skills-overrides/")
    # OpenAI reads name and description; drop the Claude-specific fields.
    return name, f"---\nname: {name}\ndescription: {json.dumps(description, ensure_ascii=False)}\n---\n{body}"


def png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()[:24]
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        errors.append(f"{path}: not a PNG")
        return 0, 0
    return struct.unpack(">II", data[16:24])


def main() -> None:
    draft = "--draft" in sys.argv
    manifest = json.loads((HERE / "plugin.json").read_text(encoding="utf-8"))
    oauth = json.loads((HERE / "oauth.json").read_text(encoding="utf-8"))
    check_manifest(manifest)
    mcp = mcp_json(oauth, draft)

    skills: dict[str, str] = {}
    for folder in sorted(p for p in SKILLS_SRC.iterdir() if p.is_dir()):
        source = OVERRIDES / folder.name / "SKILL.md"
        if not source.exists():
            source = folder / "SKILL.md"
        name, text = skill_text(source, manifest["name"])
        check(name == folder.name, f"{source}: name {name!r} must match folder {folder.name!r}")
        skills[folder.name] = text
    check(len(skills) > 0, "no skills found")

    width, height = png_size(ICON)
    check(width == height and 48 <= width <= 4096, f"icon must be square, 48-4096 px (is {width}x{height})")
    check(ICON.stat().st_size <= 5 * 1024 * 1024, "icon over 5 MiB")

    if errors:
        print("Build failed:\n- " + "\n- ".join(errors), file=sys.stderr)
        sys.exit(1)

    DIST.mkdir(exist_ok=True)
    out = DIST / f"{manifest['name']}-{manifest['version']}{'-draft' if draft else ''}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("plugin.json", json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        zf.writestr("mcp.json", json.dumps(mcp, indent=2, ensure_ascii=False) + "\n")
        for folder, text in skills.items():
            zf.writestr(f"skills/{folder}/SKILL.md", text)
        zf.write(ICON, "assets/icon.png")

    print(f"Built {out.relative_to(REPO)} ({len(skills)} skills, icon {width}x{height})")
    if draft:
        print("DRAFT: sign-in settings are empty, so the upload's auth check will fail. Fill in oauth.json for a final build.")


if __name__ == "__main__":
    main()
