from __future__ import annotations

import subprocess
import sys
import types

import rscapi.cli.registry
from rscapi.cli import main
from rscapi.cli.registry import ParamKind, build_registry

from .conftest import ROOT, SPEC_GET_OPS


def test_registry_covers_exactly_the_spec_get_operations():
    registry = {op.op_id: {p.name: p.required for p in op.params} for op in build_registry()}
    spec = {
        op_id: {p["name"]: p.get("required", False) for p in op.get("parameters", [])}
        for op_id, (_, op) in SPEC_GET_OPS.items()
    }
    assert registry.keys() == spec.keys(), "registry op ids differ from the spec's GET operationIds"
    for op_id in spec:
        assert registry[op_id] == spec[op_id], f"{op_id}: parameters or required-ness differ from the spec"


def test_every_parameter_has_a_known_kind():
    unknown = [(op.op_id, p.name) for op in build_registry() for p in op.params if p.kind is ParamKind.OTHER]
    assert unknown == [], "generated annotations the CLI cannot convert; extend ParamKind"


def test_committed_op_docs_match_the_spec_snapshot(tmp_path):
    out = tmp_path / "op_docs.py"
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "gen_cli_docs.py"), str(ROOT / "openapi" / "openapi.json"), str(out)],
        check=True,
    )
    committed = (ROOT / "rscapi" / "cli" / "op_docs.py").read_text(encoding="utf-8")
    assert out.read_text(encoding="utf-8") == committed, "rscapi/cli/op_docs.py is stale; rerun scripts/gen_cli_docs.py"


def test_an_empty_client_is_an_error_not_an_empty_command_list(monkeypatch, capsys):
    monkeypatch.setattr(rscapi.cli.registry.rscapi, "api", types.ModuleType("rscapi.api"))
    assert main(["--help"]) == 1, "rsc should fail when the generated client has no GET operations"
    assert "no GET operations found" in capsys.readouterr().err
