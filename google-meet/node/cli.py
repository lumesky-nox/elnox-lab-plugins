"""`elnox meet node ...` subcommand tree, wired under the ``elnox meet`` parser."""

from __future__ import annotations

import argparse
import asyncio
import getpass
import json
import ssl
import sys

from .client import NodeClient
from .registry import NodeRegistry
from .server import NodeServer


def register_cli(subparser: argparse.ArgumentParser) -> None:
    """Add ``run / list / approve / remove / status / ping`` subparsers to the ``node`` parser."""
    sp = subparser.add_subparsers(dest="node_cmd", required=True)
    run = sp.add_parser("run", help="Start a node server on this machine.")
    run.add_argument("--host", default="127.0.0.1")
    run.add_argument("--port", type=int, default=18789)
    run.add_argument("--display-name", default="hermes-meet-node")
    run.add_argument("--certfile", help="TLS certificate chain (required with --keyfile outside loopback)")
    run.add_argument("--keyfile", help="TLS private key (required with --certfile outside loopback)")
    sp.add_parser("list", help="List approved remote nodes.")
    app = sp.add_parser("approve", help="Register a remote node on the gateway.")
    for arg in ("name", "url"):
        app.add_argument(arg)
    app.add_argument("token", nargs="?", help="Omit to enter the token at a hidden prompt")
    for name, help_ in (("remove", "Forget a registered node."), ("status", "Ping a registered node."),
                        ("ping", "Alias for status.")):
        sp.add_parser(name, help=help_).add_argument("name")
    for p in sp.choices.values():
        p.set_defaults(func=node_command)


def _cmd_run(args: argparse.Namespace, reg: NodeRegistry) -> int:
    try:
        if bool(args.certfile) != bool(args.keyfile):
            raise ValueError("--certfile and --keyfile must be provided together")
        tls = None
        if args.certfile:
            tls = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            tls.load_cert_chain(args.certfile, args.keyfile)
        server = NodeServer(host=args.host, port=args.port, display_name=args.display_name, tls=tls)
        server.ensure_token()
        print(f"[meet-node] {server.display_name} listening on {args.host}:{args.port} "
              f"({'TLS' if tls else 'loopback'})\n[meet-node] token file: {server.token_path}")
        asyncio.run(server.serve())
    except KeyboardInterrupt:
        pass
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"[meet-node] error: {exc}", file=sys.stderr)
        return 2
    return 0


def _cmd_list(args: argparse.Namespace, reg: NodeRegistry) -> int:
    nodes = reg.list_all()
    if not nodes:
        print("no nodes registered")
    for n in nodes:
        print(f"{n['name']}\t{n['url']}")
    return 0


def _cmd_approve(args: argparse.Namespace, reg: NodeRegistry) -> int:
    from .protocol import validate_node_url
    try:
        validate_node_url(args.url)
        if args.token is None and not sys.stdin.isatty():
            raise ValueError("interactive terminal required to enter the Meet node token")
        reg.add(args.name, args.url, args.token if args.token is not None else getpass.getpass("Meet node token: "))
    except (ValueError, EOFError) as exc:
        print(f"[meet-node] error: {exc}", file=sys.stderr)
        return 2
    print(f"approved node {args.name!r} at {args.url}")
    return 0


def _cmd_remove(args: argparse.Namespace, reg: NodeRegistry) -> int:
    ok = reg.remove(args.name)
    print(f"removed {args.name!r}" if ok else f"no such node: {args.name!r}")
    return 0 if ok else 1


def _cmd_ping(args: argparse.Namespace, reg: NodeRegistry) -> int:
    entry = reg.get(args.name)
    if entry is None:
        print(f"no such node: {args.name!r}", file=sys.stderr)
        return 1
    try:
        result = NodeClient(entry["url"], entry["token"]).ping()
    except Exception as exc:
        print(json.dumps({"ok": False, "error": str(exc)}))
        return 1
    print(json.dumps({"ok": True, "node": args.name, **result}))
    return 0


_COMMANDS = {
    "run": _cmd_run,
    "list": _cmd_list,
    "approve": _cmd_approve,
    "remove": _cmd_remove,
    "status": _cmd_ping,
    "ping": _cmd_ping}


def node_command(args: argparse.Namespace) -> int:
    """Dispatch for ``elnox meet node ...``; returns a process exit code."""
    cmd = getattr(args, "node_cmd", None)
    handler = _COMMANDS.get(cmd or "")
    if handler is None:
        print(f"unknown node command: {cmd!r}", file=sys.stderr)
        return 2
    # ``run`` never touches the registry; constructing it is side-effect free.
    return handler(args, NodeRegistry())
