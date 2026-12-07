from __future__ import annotations

import argparse
import json
import re
from typing import Any, Collection, Dict, List, Tuple
from urllib.parse import parse_qsl, urlsplit

import aiohttp
import pytest
from dateutil.parser import isoparse

import rscapi.cli
from rscapi.cli import main
from rscapi.cli.registry import Operation, Param, ParamKind, build_registry

from .conftest import SERVER, SPEC_GET_OPS

PROD = "https://api.rscna.com"


def flag(name: str) -> str:
    return "--" + re.sub("_+", "-", name)


def command_for(op_id: str, tag: str) -> List[str]:
    match = re.fullmatch(r"(?:(.*)_)?(list|retrieve)(\d*)", op_id[len(tag.replace("-", "_")) + 1:])
    assert match, f"{op_id} is not a list/retrieve operation"
    stem, verb, number = match.groups()
    words = [stem.replace("_", "-") if stem else "", {"list": "list", "retrieve": "get"}[verb], number]
    return [tag, "-".join(w for w in words if w)]


def sample(schema: Dict[str, Any]) -> Tuple[str, List[str]]:
    """(argv text, values the server should receive) for one parameter schema."""
    if schema.get("type") == "array":
        values = [sample(schema["items"])[0], sample(schema["items"])[0] + "0"]
        return ",".join(values), values
    if "enum" in schema:
        value = str(schema["enum"][0])
    else:
        value = {
            "integer": "1",
            "number": "1.5",
            "boolean": "true",
        }.get(str(schema.get("type")), "2024-01-02T03:04:05" if schema.get("format") == "date-time" else "abc")
    return value, [value]


def query_pairs(url: str, datetimes: Collection[str] = ()) -> List[Tuple[str, str]]:
    """Sorted (name, value) pairs; list values split on commas, `datetimes` compared as instants."""
    return sorted(
        (k, isoparse(part).isoformat() if k in datetimes else part)
        for k, v in parse_qsl(urlsplit(url).query)
        for part in v.split(",")
    )


def run(capsys, *argv: str) -> Tuple[int, str, str]:
    code = main(list(argv))
    out, err = capsys.readouterr()
    return code, out, err


def envelope_pages(rows: List[Any]):
    def respond(url: str):
        query = dict(parse_qsl(urlsplit(url).query))
        offset, limit = int(query.get("offset", 0)), int(query.get("limit", 100))
        page = {"count": len(rows), "next": None, "previous": None, "results": rows[offset:offset + limit]}
        return 200, "application/json", json.dumps(page).encode()

    return respond


@pytest.mark.parametrize("op_id", sorted(SPEC_GET_OPS))
def test_every_get_operation_round_trips_to_its_spec_path(op_id, transport, capsys):
    path, op = SPEC_GET_OPS[op_id]
    argv = command_for(op_id, op["tags"][0])
    expected_path = SERVER + path
    expected_query = []
    datetimes = set()
    for param in op.get("parameters", []):
        if param["name"] == "format":
            continue
        text, values = sample(param["schema"])
        if param["in"] == "path":
            expected_path = expected_path.replace("{" + param["name"] + "}", text)
            argv += [text] if param["name"] == "id" else [flag(param["name"]), text]
        else:
            argv += [flag(param["name"]), text]
            expected_query += [(param["name"], v) for v in values]
            if param["schema"].get("format") == "date-time":
                datetimes.add(param["name"])

    code, _, err = run(capsys, *argv)

    assert code == 0, f"rsc {' '.join(argv)} failed: {err}"
    [request] = transport.requests
    assert request.method == "GET"
    assert request.url.startswith(PROD + expected_path + ("?" if expected_query else "")), request.url
    assert urlsplit(request.url).path == expected_path
    assert query_pairs(request.url, datetimes) == sorted(expected_query)


@pytest.mark.parametrize("op", build_registry(), ids=lambda op: f"{op.group} {op.command}")
def test_every_command_help_exits_zero(op, capsys):
    code, out, _ = run(capsys, op.group, op.command, "--help")
    assert code == 0
    assert out.startswith(f"usage: rsc {op.group} {op.command}")


def test_api_param_colliding_with_a_control_flag_fails_parser_construction(monkeypatch):
    clash = Operation("x_list", "x", "list", object, (Param("all", ParamKind.BOOL, False, False, ""),), "")
    monkeypatch.setattr(rscapi.cli, "build_registry", lambda: (clash,))
    with pytest.raises(argparse.ArgumentError, match="--all"):
        main(["x", "list"])


def test_wire_spelling_is_an_alias_of_the_kebab_flag(transport, capsys):
    run(capsys, "league-players", "list", "--season-number", "5")
    run(capsys, "league-players", "list", "--season_number", "5")
    run(capsys, "integrations", "events-list", "--created_at__gte", "2024-01-02T03:04:05Z")
    queries = [query_pairs(r.url, {"created_at__gte"}) for r in transport.requests]
    assert queries[0] == queries[1] == [("season_number", "5")]
    assert queries[2] == [("created_at__gte", "2024-01-02T03:04:05+00:00")]


def test_list_params_accept_repeats_and_commas_and_bools_accept_yes(transport, capsys):
    run(capsys, "teams", "list", "--seasons", "22,23", "--seasons", "24")
    run(capsys, "league-players", "list", "--captain", "YES")
    assert query_pairs(transport.requests[0].url) == [("seasons", "22"), ("seasons", "23"), ("seasons", "24")]
    assert query_pairs(transport.requests[1].url) == [("captain", "true")]


def test_all_fetches_every_page_and_prints_the_merged_results(transport, capsys):
    rows = [{"id": i} for i in range(5)]
    transport.respond = envelope_pages(rows)

    code, out, _ = run(capsys, "league-players", "list", "--limit", "2", "--all")

    assert code == 0
    assert json.loads(out) == rows
    offsets = [dict(parse_qsl(urlsplit(r.url).query))["offset"] for r in transport.requests]
    assert offsets == ["0", "2", "4"], "one request per page, advancing by page length"


def test_all_on_a_non_paginated_command_is_a_usage_error(transport, capsys):
    code, _, err = run(capsys, "leagues", "get", "1", "--all")
    assert code == 2
    assert "--all" in err
    assert transport.requests == []


def test_table_prints_dotted_fields_and_notes_more_pages(transport, capsys):
    rows = [{"id": 7, "player": {"name": "Squashy"}, "status": "RO", "tags": ["a"]},
            {"id": 8, "player": {"name": "Kaeso"}, "status": "FA", "tags": []}]
    transport.respond = lambda url: (200, "application/json",
                                     json.dumps({"count": 40, "results": rows}).encode())

    code, out, err = run(capsys, "league-players", "list", "-o", "table", "--fields", "id,player.name,tags")

    assert code == 0
    assert [line.split() for line in out.splitlines()] == [
        ["id", "player.name", "tags"],
        ["--", "-----------", "-----"],
        ["7", "Squashy", '["a"]'],
        ["8", "Kaeso", "[]"],
    ]
    assert "showing 2 of 40 (use --all)" in err


def test_table_defaults_to_top_level_scalar_fields(transport, capsys):
    transport.respond = lambda url: (200, "application/json",
                                     json.dumps({"id": 3, "name": "RSC", "season": {"id": 9}}).encode())
    _, out, _ = run(capsys, "leagues", "get", "3", "-o", "table")
    assert out.splitlines()[0].split() == ["id", "name"]
    assert out.splitlines()[2].split() == ["3", "RSC"]


def test_csv_is_requested_from_the_server_and_passed_through(transport, capsysbinary):
    body = "id,name\r\n1,Zoë\r\n".encode()
    transport.respond = lambda url: (200, "text/csv; charset=utf-8", body)

    code = main(["numbers", "mmr-list", "-o", "csv", "--limit", "1"])

    assert code == 0
    assert capsysbinary.readouterr().out == body
    assert query_pairs(transport.requests[0].url) == [("format", "csv"), ("limit", "1")]
    assert transport.requests[0].headers["Accept"] == "text/csv", "DRF answers 406 to format=csv with Accept: json"


def test_csv_on_a_command_without_server_csv_is_a_usage_error(transport, capsys):
    code, _, err = run(capsys, "leagues", "list", "-o", "csv")
    assert code == 2
    assert "-o csv" in err
    assert transport.requests == []


def test_http_error_exits_1_with_the_body_on_stderr(transport, capsys):
    transport.respond = lambda url: (404, "application/json", b'{"detail":"No Franchise matches the given query."}')
    code, out, err = run(capsys, "franchises", "get", "999999")
    assert code == 1
    assert out == ""
    assert "404" in err and "No Franchise matches" in err


def test_unauthorized_names_the_key_variable(transport, capsys):
    transport.respond = lambda url: (403, "application/json", b'{"detail":"no"}')
    _, _, err = run(capsys, "leagues", "list")
    _, _, staging_err = run(capsys, "leagues", "list", "--staging")
    assert "RSC_API_KEY" in err
    assert "RSC_STAGING_API_KEY" in staging_err


def test_unparseable_int_is_a_usage_error(transport, capsys):
    code, _, err = run(capsys, "league-players", "list", "--limit", "abc")
    assert code == 2
    assert "--limit" in err
    assert transport.requests == []


def test_generated_validation_failure_is_a_usage_error_before_any_request(transport, capsys):
    code, _, err = run(capsys, "stats", "idr-list", "--tier", "0")
    assert code == 2
    assert "--tier" in err
    assert transport.requests == []


def test_network_failure_exits_3(transport, capsys):
    def refuse(url):
        raise aiohttp.ClientConnectionError("connection refused")

    transport.respond = refuse
    code, out, err = run(capsys, "leagues", "list")
    assert code == 3
    assert out == ""
    assert "connection refused" in err


def test_api_key_is_sent_only_when_set_and_staging_uses_its_own_host_and_key(transport, capsys, monkeypatch):
    run(capsys, "leagues", "list")
    monkeypatch.setenv("RSC_API_KEY", "prod-key")
    monkeypatch.setenv("RSC_STAGING_API_KEY", "staging-key")
    run(capsys, "leagues", "list")
    run(capsys, "leagues", "list", "--staging")
    monkeypatch.setenv("RSC_API_HOST", "http://localhost:8000/")
    run(capsys, "leagues", "list")

    first, prod, staging, local = transport.requests
    assert "Api-Key" not in first.headers
    assert prod.headers["Api-Key"] == "prod-key" and prod.url.startswith(PROD + SERVER + "/leagues/")
    assert staging.headers["Api-Key"] == "staging-key"
    assert staging.url.startswith("https://staging-api.rscna.com" + SERVER + "/leagues/")
    assert local.url.startswith("http://localhost:8000" + SERVER + "/leagues/")


def test_verbose_prints_the_request_line(transport, capsys):
    _, _, err = run(capsys, "leagues", "list", "-v")
    assert err.strip() == f"GET {PROD}{SERVER}/leagues/ -> 200"
