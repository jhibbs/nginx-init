from __future__ import annotations

import argparse
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from . import __version__


def eprint(message: str) -> None:
    print(message, file=sys.stderr)


def prompt(label: str, default: str | None = None) -> str:
    if default is None:
        value = input(f"{label}: ")
    else:
        value = input(f"{label} [{default}]: ")
        if value.strip() == "":
            value = default
    return value.strip()


def prompt_yes_no(question: str, default: bool = False) -> bool:
    suffix = "[Y/n]" if default else "[y/N]"
    while True:
        value = input(f"{question} {suffix}: ").strip().lower()
        if value == "":
            return default
        if value in {"y", "yes"}:
            return True
        if value in {"n", "no"}:
            return False
        eprint("Please answer y or n.")


_PORT_RE = re.compile(r"^\d{1,5}$")


def prompt_port(label: str, default: int) -> int:
    while True:
        raw = prompt(label, str(default))
        if not _PORT_RE.match(raw):
            eprint("Please enter a valid port (1-65535).")
            continue
        port = int(raw)
        if 1 <= port <= 65535:
            return port
        eprint("Please enter a valid port (1-65535).")


def normalize_prefix(prefix: str) -> str:
    prefix = prefix.strip()
    if not prefix.startswith("/"):
        prefix = "/" + prefix
    if not prefix.endswith("/"):
        prefix = prefix + "/"
    return prefix


def safe_filename(value: str) -> str:
    for ch in ["/", "\\", ":"]:
        value = value.replace(ch, "_")
    return value


def render_proxy_block(location: str, upstream: str) -> list[str]:
    return [
        f"    location {location} {{",
        f"        proxy_pass {upstream};",
        "        proxy_http_version 1.1;",
        "        proxy_set_header Host $host;",
        "        proxy_set_header X-Real-IP $remote_addr;",
        "        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;",
        "        proxy_set_header X-Forwarded-Proto $scheme;",
        "        proxy_set_header Upgrade $http_upgrade;",
        '        proxy_set_header Connection "upgrade";',
        "    }",
    ]


@dataclass(frozen=True)
class Answers:
    domain: str
    root_path: str
    mode: str
    app_port: int | None
    api_port: int | None
    api_prefix: str | None


def ask_questions() -> Answers:
    domain = ""
    while domain == "":
        domain = prompt("Domain name (server_name)")
        if domain == "":
            eprint("Domain name is required.")

    root_path = prompt("Root path", os.getcwd())

    mode = ""
    while mode not in {"static", "proxy"}:
        mode = prompt("Mode (static/proxy)", "proxy").lower()
        if mode not in {"static", "proxy"}:
            eprint("Please enter 'static' or 'proxy'.")

    app_port: int | None = None
    api_port: int | None = None
    api_prefix: str | None = None

    if mode == "proxy":
        app_port = prompt_port("App port", 3000)
        if prompt_yes_no("Add optional API proxy block?", default=False):
            api_port = prompt_port("API port", 4000)
            api_prefix = normalize_prefix(prompt("API path prefix", "/api/"))

    return Answers(
        domain=domain,
        root_path=root_path,
        mode=mode,
        app_port=app_port,
        api_port=api_port,
        api_prefix=api_prefix,
    )


def render_config(a: Answers) -> str:
    lines: list[str] = []
    lines.append("server {")
    lines.append("    listen 80;")
    lines.append(f"    server_name {a.domain};")
    lines.append("")
    lines.append(f"    root {a.root_path};")
    lines.append("    index index.html index.htm;")
    lines.append("")

    if a.mode == "static":
        lines.append("    location / {")
        lines.append("        try_files $uri $uri/ =404;")
        lines.append("    }")
    else:
        assert a.app_port is not None
        lines.extend(render_proxy_block("/", f"http://127.0.0.1:{a.app_port}"))
        if a.api_port is not None and a.api_prefix is not None:
            lines.append("")
            lines.extend(render_proxy_block(a.api_prefix, f"http://127.0.0.1:{a.api_port}"))

    lines.append("}")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]

    parser = argparse.ArgumentParser(
        prog="nginx-init",
        description="Interactive wizard to generate an Nginx server block.",
        add_help=True,
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"nginx-init {__version__}",
    )
    _ = parser.parse_args(argv)

    answers = ask_questions()
    config = render_config(answers)

    if prompt_yes_no("Write config to a file?", default=False):
        default_out = f"./{safe_filename(answers.domain)}.conf"
        out_raw = prompt("Output file", default_out)
        out_path = Path(out_raw)
        if out_path.parent != Path("."):
            out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(config, encoding="utf-8")
        eprint(f"Wrote: {out_path}")

    sys.stdout.write(config)
    return 0
