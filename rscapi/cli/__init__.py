"""`rsc`: query the RSC API's GET endpoints from a terminal.

Commands, flags and help all come from `build_registry()`, so `make update` needs no edits here.
"""
from __future__ import annotations

import argparse
import asyncio
import itertools
import json
import os
import re
import sys
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Callable, Dict, List, Optional, Sequence

import aiohttp
import pydantic

from rscapi.api_client import ApiClient
from rscapi.configuration import Configuration

from .registry import FORMAT, OFFSET, Operation, Param, ParamKind, RegistryError, build_registry

__all__ = ["main"]


@dataclass(frozen=True)
class _Target:
    origin: str
    key_var: str


_PROD = _Target("https://api.rscna.com", "RSC_API_KEY")
_STAGING = _Target("https://staging-api.rscna.com", "RSC_STAGING_API_KEY")
_HOST_VAR = "RSC_API_HOST"
_DEFAULT_TIMEOUT = 30.0


@dataclass(frozen=True)
class _Reply:
    status: int
    reason: str
    content_type: str
    body: bytes


_BOOLEANS = {"true": True, "yes": True, "1": True, "false": False, "no": False, "0": False}


def _boolean(text: str) -> bool:
    if text.lower() not in _BOOLEANS:
        raise argparse.ArgumentTypeError(f"expected one of {'/'.join(_BOOLEANS)}, got {text!r}")
    return _BOOLEANS[text.lower()]


def _number(text: str) -> float | int:
    try:
        return float(text) if "." in text else int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"expected a number, got {text!r}") from None


def _iso_datetime(text: str) -> datetime:
    try:
        # fromisoformat only accepts a trailing Z from Python 3.11 on.
        return datetime.fromisoformat(text[:-1] + "+00:00" if text.endswith("Z") else text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"expected an ISO 8601 date or datetime, got {text!r}") from None


def _seconds(text: str) -> float:
    value = _number(text)
    if value <= 0:
        raise argparse.ArgumentTypeError(f"expected a positive number of seconds, got {text!r}")
    return float(value)


_CONVERTERS: Dict[ParamKind, Callable[[str], Any]] = {
    ParamKind.INT: int,
    ParamKind.STR: str,
    ParamKind.BOOL: _boolean,
    ParamKind.NUMBER: _number,
    ParamKind.DATETIME: _iso_datetime,
    ParamKind.OTHER: str,
}


def _converter(param: Param) -> Callable[[str], Any]:
    convert = _CONVERTERS[param.kind]
    if not param.many:
        return convert

    def convert_each(text: str) -> List[Any]:
        return [convert(part) for part in text.split(",")]

    # argparse names the converter in its "invalid <name> value" message.
    convert_each.__name__ = getattr(convert, "__name__", "value")
    return convert_each


def _flag(name: str) -> str:
    return "--" + re.sub("_+", "-", name)


def _build_parser(ops: Sequence[Operation]) -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(prog="rsc", description="Query the RSC API's GET endpoints.")
    groups = root.add_subparsers(dest="_group", metavar="GROUP", required=True)
    for group, grouped in itertools.groupby(ops, key=lambda op: op.group):
        group_ops = list(grouped)
        commands = groups.add_parser(
            group, help=", ".join(op.command for op in group_ops)
        ).add_subparsers(dest="_command", metavar="COMMAND", required=True)
        for op in group_ops:
            leaf = commands.add_parser(
                op.command,
                help=op.doc.partition("\n")[0],
                description=op.doc,
                formatter_class=argparse.RawDescriptionHelpFormatter,
                allow_abbrev=False,
            )
            _add_controls(leaf)
            params = leaf.add_argument_group("parameters")
            for param in op.params:
                if param.name != FORMAT:
                    _add_param(params, param)
            leaf.set_defaults(_op=op, _parser=leaf)
    return root


def _add_controls(leaf: argparse.ArgumentParser) -> None:
    controls = leaf.add_argument_group("output and connection")
    controls.add_argument("-o", "--output", choices=("json", "table", "csv"), default="json",
                          help="json (default), table, or csv (server-side, commands that support it)")
    controls.add_argument("--fields", type=lambda text: text.split(","), metavar="A.B,C",
                          help="table columns as dotted paths (default: top-level scalar fields)")
    controls.add_argument("--all", action="store_true", help="fetch every page (paginated commands only)")
    controls.add_argument("--staging", action="store_true",
                          help=f"use {_STAGING.origin} and ${_STAGING.key_var}")
    controls.add_argument("--host", metavar="URL",
                          help=f"API origin (default: ${_HOST_VAR} or {_PROD.origin})")
    controls.add_argument("--timeout", type=_seconds, default=_DEFAULT_TIMEOUT, metavar="SECONDS",
                          help=f"request timeout (default: {_DEFAULT_TIMEOUT:g})")
    controls.add_argument("-v", "--verbose", action="store_true", help="print each request to stderr")


def _add_param(params: argparse._ArgumentGroup, param: Param) -> None:
    help_ = param.help + (" (repeat or comma-separate)" if param.many else "")
    if param.name == "id" and param.required:
        params.add_argument("id", type=_converter(param), metavar="ID", help=help_)
        return
    flags = [_flag(param.name)]
    if flags[0] != "--" + param.name:
        flags.append("--" + param.name)
    params.add_argument(*flags, dest=param.name, type=_converter(param), required=param.required,
                        action="append" if param.many else "store", metavar=param.kind.name, help=help_)


def _usage_problem(op: Operation, ns: argparse.Namespace) -> Optional[str]:
    if ns.all and not op.paginated:
        return "--all needs a paginated command"
    if ns.output == "csv" and not op.supports_csv:
        return "-o csv needs a command with server-side CSV"
    if ns.output == "csv" and ns.all:
        return "--all cannot be combined with -o csv"
    if ns.fields and ns.output != "table":
        return "--fields applies only to -o table"
    return None


def _call_kwargs(op: Operation, ns: argparse.Namespace) -> Dict[str, Any]:
    kwargs: Dict[str, Any] = {"_request_timeout": ns.timeout}
    for param in op.params:
        value = getattr(ns, param.name, None)
        if value is not None:
            kwargs[param.name] = [v for chunk in value for v in chunk] if param.many else value
    if ns.output == "csv":
        # The generated client sends Accept: application/json, which DRF rejects with 406 next to format=csv.
        kwargs.update({FORMAT: "csv", "_headers": {"Accept": "text/csv"}})
    return kwargs


def _configuration(ns: argparse.Namespace) -> tuple[Configuration, str]:
    target = _STAGING if ns.staging else _PROD
    origin = (ns.host or os.environ.get(_HOST_VAR) or target.origin).rstrip("/")
    # The /api/v1 prefix comes from the generated default so a spec bump follows regeneration.
    config = Configuration(host=origin + Configuration().host)
    key = os.environ.get(target.key_var)
    if key:
        config.api_key["Api-Key"] = key
    return config, target.key_var


async def _execute(op: Operation, kwargs: Dict[str, Any], ns: argparse.Namespace,
                   config: Configuration) -> _Reply:
    async with ApiClient(config) as client:
        call = getattr(op.api_cls(client), op.op_id + "_without_preload_content")

        async def get(page_kwargs: Dict[str, Any]) -> _Reply:
            response = await call(**page_kwargs)
            body = await response.read()
            if ns.verbose:
                print(f"GET {response.url} -> {response.status}", file=sys.stderr)
            return _Reply(response.status, response.reason or "",
                          response.headers.get("Content-Type", ""), body)

        if not ns.all:
            return await get(kwargs)
        rows: List[Any] = []
        offset = kwargs.get(OFFSET, 0)
        while True:
            reply = await get({**kwargs, OFFSET: offset})
            if reply.status >= 400:
                return reply
            page = json.loads(reply.body)
            if not isinstance(page, dict) or not isinstance(page.get("results"), list):
                return reply
            rows.extend(page["results"])
            offset += len(page["results"])
            if not page["results"] or offset >= page.get("count", 0):
                return _Reply(200, "OK", "application/json", json.dumps(rows).encode())


def _render(reply: _Reply, ns: argparse.Namespace, key_var: str) -> int:
    if reply.status >= 400:
        print(f"rsc: HTTP {reply.status} {reply.reason}", file=sys.stderr)
        print(reply.body.decode("utf-8", "replace"), file=sys.stderr)
        if reply.status in (401, 403):
            print(f"hint: ${key_var} is unset or not a valid key for this host", file=sys.stderr)
        return 1
    if ns.output == "csv" or "json" not in reply.content_type:
        sys.stdout.flush()
        sys.stdout.buffer.write(reply.body)
        sys.stdout.buffer.flush()
        return 0
    payload = json.loads(reply.body)
    if ns.output == "table":
        _print_table(payload, ns.fields)
    else:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0


def _print_table(payload: Any, fields: Optional[List[str]]) -> None:
    if isinstance(payload, dict) and isinstance(payload.get("results"), list):
        rows = payload["results"]
        if payload.get("count", 0) > len(rows):
            print(f"showing {len(rows)} of {payload['count']} (use --all)", file=sys.stderr)
    else:
        rows = payload if isinstance(payload, list) else [payload]
    rows = [row if isinstance(row, dict) else {"value": row} for row in rows]
    columns = fields or ([k for k, v in rows[0].items() if not isinstance(v, (dict, list))] if rows else [])
    if not columns:
        return
    table = [columns] + [[_cell(row, column) for column in columns] for row in rows]
    widths = [max(len(line[i]) for line in table) for i in range(len(columns))]
    table.insert(1, ["-" * w for w in widths])
    for line in table:
        print("  ".join(cell.ljust(w) for cell, w in zip(line, widths)).rstrip())


def _cell(row: Dict[str, Any], path: str) -> str:
    value: Any = row
    for key in path.split("."):
        value = value.get(key) if isinstance(value, dict) else None
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    return json.dumps(value, separators=(",", ":"), ensure_ascii=False)


def _usage_error(leaf: argparse.ArgumentParser, message: str) -> int:
    leaf.print_usage(sys.stderr)
    print(f"{leaf.prog}: error: {message}", file=sys.stderr)
    return 2


def main(argv: Optional[Sequence[str]] = None) -> int:
    try:
        parser = _build_parser(build_registry())
    except RegistryError as exc:
        print(f"rsc: {exc}", file=sys.stderr)
        return 1
    try:
        ns = parser.parse_args(argv)
    except SystemExit as exit_:
        return int(exit_.code or 0)
    op: Operation = ns._op
    problem = _usage_problem(op, ns)
    if problem:
        return _usage_error(ns._parser, problem)
    config, key_var = _configuration(ns)
    try:
        reply = asyncio.run(_execute(op, _call_kwargs(op, ns), ns, config))
    except pydantic.ValidationError as exc:
        return _usage_error(ns._parser, "; ".join(
            f"{_flag(str(err['loc'][0]))}: {err['msg']}" for err in exc.errors()))
    except (aiohttp.ClientError, asyncio.TimeoutError) as exc:
        print(f"rsc: network error: {exc or type(exc).__name__}", file=sys.stderr)
        return 3
    try:
        code = _render(reply, ns, key_var)
        sys.stdout.flush()
    except BrokenPipeError:
        # Point stdout at devnull so the interpreter's exit-time flush does not raise again.
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        return 0
    return code
