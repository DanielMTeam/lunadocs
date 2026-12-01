#!/usr/bin/env python3
"""Генератор страниц V3 API для lunadocs (RU + EN).

Стиль повторяет существующие страницы V2: бейдж метода, таблица параметров,
примеры на cURL/Python, формат ответа.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "src" / "content" / "docs"
BASE = "https://api.lunastore.app"

STYLE = """<style>{`
    h1#_top {
        display: none !important;
    }
    
    .sl-markdown-content,
    .content-panel {
        border-top: none !important;
        border-bottom: none !important;
    }
    
    .sl-markdown-content > h1:first-of-type {
        margin-top: 0 !important;
        padding-top: 0 !important;
    }
    
    .sl-markdown-content {
        padding-top: 0 !important;
    }
    
    .content-panel {
        padding-top: 0.0rem !important;
    }
`}</style>"""

VARIANT = {"GET": "note", "POST": "success", "DELETE": "danger"}


def curl_block(method, url, query, body):
    if query:
        qs = "&".join(f"{name}={curl_value}" for name, _, curl_value in query)
        url = f"{url}?{qs}"
    lines = [f"curl -X '{method}' \\", f"  '{url}' \\", "  -H 'accept: application/json'"]
    if body is not None:
        lines[-1] += " \\"
        lines += ["  -H 'Content-Type: application/json' \\", "  -d '" + body + "'"]
    return "\n".join("    " + line for line in lines)


def python_block(method, url, query, body):
    out = ["import requests", ""]
    if query:
        out.append("params = {")
        out += [f"    '{name}': {python_value}," for name, python_value, _ in query]
        out += ["}", ""]
    if body is not None:
        out += ["payload = " + body, ""]
        out.append(f"response = requests.{method.lower()}('{url}', json=payload)")
    elif query:
        out.append(f"response = requests.{method.lower()}('{url}', params=params)")
    else:
        out.append(f"response = requests.{method.lower()}('{url}')")
    out.append("print(response.json())")
    return "\n".join("    " + line for line in out)


def params_table(heading, rows):
    out = [
        f'### <Icon name="open-book" color="var(--sl-color-accent)" /> {{shared.{heading}}}',
        "",
        "| {shared.param} | {shared.type} | {shared.required} | {shared.description} |",
        "| :--- | :--- | :--- | :--- |",
    ]
    out += [f"| `{name}` | `{typ}` | {req} | {desc} |" for name, typ, req, desc in rows]
    return "\n".join(out)


def render(lang, page):
    spec = page[lang]
    target_file = ROOT / lang / page["rel"] if lang == "en" else ROOT / page["rel"]
    rel_import = Path(os.path.relpath(ROOT.parent.parent / "i18n" / "shared" / f"{lang}.json", target_file.parent)).as_posix()
    method = page["method"]
    parts = [
        "---",
        f"title: {spec['title']}",
        f"description: {spec['desc']}",
        "---",
        "",
        "import { Aside, Tabs, TabItem, Badge, Card, Icon } from '@astrojs/starlight/components';",
        "",
        f"import shared from '{rel_import}';",
        "",
        STYLE,
        "",
        f'# <Badge text="{method}" variant="{VARIANT[method]}" size="medium" /> `{page["path"]}`',
        "",
        spec["intro"],
        "",
        "---",
    ]
    for heading, rows in spec.get("tables", []):
        parts += ["", params_table(heading, rows), "", "---"]
    parts += [
        "",
        '### <Icon name="rocket" color="var(--sl-color-accent)" /> {shared.usageExample}',
        "",
    ]
    example = spec.get("example") or {}
    url = BASE + page["path"]
    query, body = example.get("query"), example.get("body")
    parts += [
        "<Tabs>",
        '  <TabItem label="cURL" icon="terminal">',
        "    ```bash",
        curl_block(method, url, query, body),
        "    ```",
        "  </TabItem>",
        '  <TabItem label="Python" icon="seti:python">',
        "    ```python",
        python_block(method, url, query, body),
        "    ```",
        "  </TabItem>",
        "</Tabs>",
    ]
    if example.get("note"):
        parts += ["", example["note"]]
    if spec.get("extra"):
        parts += ["", spec["extra"]]
    parts += [
        "",
        "---",
        "",
        '### <Icon name="comment-alt" color="var(--sl-color-accent)" /> {shared.responseFormat}',
        "",
        spec["resp_note"],
        "",
        "```json",
        page["resp_json"],
        "```",
    ]
    if spec.get("aside_after"):
        parts += ["", spec["aside_after"]]
    parts.append("")
    return "\n".join(parts)


def target(lang, rel):
    return ROOT / lang / rel if lang == "en" else ROOT / rel


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from v3_pages import PAGES

    written = 0
    for page in PAGES:
        for lang in ("ru", "en"):
            path = target(lang, page["rel"])
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(render(lang, page), encoding="utf-8")
            written += 1
    print(f"written {written} files")


if __name__ == "__main__":
    main()
