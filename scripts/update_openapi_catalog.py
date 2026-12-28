#!/usr/bin/env python3
"""Update the bundled OpenAPI capability catalog from the public operation index."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INDEX_URL = "https://ailingtu.com/en/openapi/operations/index.json"
DEFAULT_OUTPUT = ROOT / "packages" / "openapi-guide" / "references" / "api-catalog.md"


def fetch_json(url: str, timeout: float) -> dict:
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "lingtu-openapi-catalog/0.2"})
    try:
        with urlopen(request, timeout=timeout) as response:
            payload = response.read()
    except HTTPError as exc:
        raise ValueError(f"failed to fetch {url}: HTTP {exc.code}") from exc
    except URLError as exc:
        raise ValueError(f"failed to fetch {url}: {exc.reason}") from exc
    try:
        value = json.loads(payload)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"{url} returned invalid JSON") from exc
    if not isinstance(value, dict) or not isinstance(value.get("operations"), list):
        raise ValueError("operation index has no operations array")
    return value


def group_operations(operations: list[dict]) -> list[tuple[str, list[dict]]]:
    groups: dict[str, list[dict]] = {}
    for operation in operations:
        if not isinstance(operation, dict):
            continue
        tags = operation.get("tags") or ["Other"]
        tag = str(tags[0]) if tags else "Other"
        groups.setdefault(tag, []).append(operation)
    return list(groups.items())


def render_catalog(index: dict, index_url: str) -> str:
    version = index.get("version", "?")
    last_updated = index.get("lastUpdated", "?")
    workflows = index.get("workflows") or []
    origin = "https://ailingtu.com"
    english_prefix = "/en"
    if isinstance(workflows, list) and workflows:
        markdown = str(workflows[0].get("markdown", "")) if isinstance(workflows[0], dict) else ""
        if markdown.startswith("/en/"):
            english_prefix = "/en"
        elif markdown.startswith("/pt/"):
            english_prefix = "/pt"
    lines = [
        "# LINGTU AI OpenAPI capability catalog",
        "",
        "Bundled discovery snapshot for offline use only.",
        "",
        f"- API version: `{version}`",
        f"- Last updated: `{last_updated}`",
        f"- Operation index: <{index_url}>",
        "- Source project: `www.ailingtu/data/openapi.ts`",
        "- Human documentation: <https://ailingtu.com/openapi> (EN: <https://ailingtu.com/en/openapi>, PT: <https://ailingtu.com/pt/openapi>)",
        "- Canonical schema: <https://ailingtu.com/openapi.json>",
        "- Plan prerequisite: protected API calls require a Basic plan or higher API Key; the Free plan has 0 req/min and no OpenAPI access.",
        "",
        "When network access is available, use the current public operation index and focused operation documents instead of relying on this snapshot.",
        "",
    ]
    if workflows:
        lines.extend(["## Workflows", ""])
        for workflow in workflows:
            if not isinstance(workflow, dict) or not workflow.get("id"):
                continue
            workflow_id = workflow["id"]
            markdown_path = str(workflow.get("markdown", f"/openapi/workflows/{workflow_id}.md"))
            url = f"{origin}{markdown_path}"
            label = workflow_id.replace("-", " ").capitalize()
            lines.append(f"- [{label}]({url})")
        lines.append("")
    for tag, operations in group_operations(index["operations"]):
        lines.extend([
            f"## {tag} ({len(operations)})",
            "",
            "| operationId | Method | Path | Purpose |",
            "|---|---|---|---|",
        ])
        for operation in operations:
            purpose = operation.get("title") or operation.get("summary") or ""
            purpose = " ".join(str(purpose).split()).replace("|", "\\|")
            operation_id = operation.get("operationId", "")
            method = operation.get("method", "")
            path = operation.get("path", "")
            lines.append(f"| `{operation_id}` | {method} | `{path}` | {purpose} |")
        lines.append("")
    lines.extend([
        "## Shared contract facts",
        "",
        "- Production API base URL: `https://api.ailingtu.com`.",
        "- Protected operations use the `x-api-key` request header.",
        "- JSON calls succeed only when the HTTP status is successful and the response body satisfies the documented success contract, currently `code === 0` for the shared response envelope.",
        "- Keep API keys on the server; never place them in browser code, logs, or public files.",
        "- Retry guidance and exceptions must be taken from the current focused operation document.",
        "- TikTok Shop proxy endpoints only forward requests; upstream errors come from TikTok Shop. For official platform troubleshooting, see the TikTok Shop TTS Open Toolkit CLI: <https://partner.tiktokshop.com/docv2/page/tts-open-toolkit-cli>.",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Update packages/openapi-guide/references/api-catalog.md from the public OpenAPI operation index.")
    parser.add_argument("--index-url", default=DEFAULT_INDEX_URL)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--timeout", type=float, default=15.0)
    args = parser.parse_args()
    try:
        index = fetch_json(args.index_url, args.timeout)
        output = args.output.expanduser().resolve()
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render_catalog(index, args.index_url), encoding="utf-8")
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"[ok] updated {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
