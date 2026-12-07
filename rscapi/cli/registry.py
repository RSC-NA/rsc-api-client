"""Every GET operation of the generated client, read from the `rscapi.api.*Api` classes.

Nothing here names an endpoint: regenerating the client regenerates the registry.
"""
from __future__ import annotations

import datetime
import enum
import inspect
import re
import types
import typing
from dataclasses import dataclass
from typing import Any, Dict, Tuple

import rscapi.api

from .op_docs import OP_DOCS


# DRF conventions the CLI builds on: limit/offset paging and the `format` renderer switch.
LIMIT, OFFSET, FORMAT = "limit", "offset", "format"


class RegistryError(Exception):
    """The generated client no longer has the shape this module reads."""


class ParamKind(enum.Enum):
    INT = "int"
    STR = "str"
    BOOL = "bool"
    NUMBER = "number"
    DATETIME = "datetime"
    OTHER = "other"


@dataclass(frozen=True)
class Param:
    name: str
    kind: ParamKind
    many: bool
    required: bool
    help: str


@dataclass(frozen=True)
class Operation:
    op_id: str
    group: str
    command: str
    api_cls: type
    params: Tuple[Param, ...]
    doc: str

    @property
    def paginated(self) -> bool:
        return {LIMIT, OFFSET} <= {p.name for p in self.params}

    @property
    def supports_csv(self) -> bool:
        return any(p.name == FORMAT for p in self.params)


_VERBS = {"list": "list", "retrieve": "get"}
# drf-spectacular numbers a clashing operationId (`x_retrieve_2`) and the generator names it `x_retrieve2`.
_GET_NAME = re.compile(r"(?:(.*)_)?(list|retrieve)(\d*)")
_BASE_KINDS = {
    bool: ParamKind.BOOL,
    int: ParamKind.INT,
    float: ParamKind.NUMBER,
    str: ParamKind.STR,
    datetime.datetime: ParamKind.DATETIME,
}
_UNION_TYPES = (typing.Union, getattr(types, "UnionType", typing.Union))


def build_registry() -> Tuple[Operation, ...]:
    ops = [
        _operation(cls, name)
        for _, cls in inspect.getmembers(rscapi.api, inspect.isclass)
        if cls.__name__.endswith("Api")
        for name, _ in inspect.getmembers(cls, inspect.iscoroutinefunction)
        if not name.startswith("_") and _GET_NAME.fullmatch(name)
    ]
    if not ops:
        where = getattr(rscapi, "__file__", None) or f"a namespace package at {list(rscapi.__path__)}"
        raise RegistryError(f"no GET operations found; rscapi was imported from {where}. "
                            "A leftover rscapi directory on sys.path can shadow the installed package.")
    ops.sort(key=lambda o: (o.group, o.command))
    seen: Dict[Tuple[str, str], str] = {}
    for op in ops:
        key = (op.group, op.command)
        if key in seen:
            raise RegistryError(f"`rsc {' '.join(key)}` names both {seen[key]} and {op.op_id}")
        seen[key] = op.op_id
    return tuple(ops)


def _operation(cls: type, op_id: str) -> Operation:
    group = re.sub(r"(?<!^)(?=[A-Z])", "-", cls.__name__[: -len("Api")]).lower()
    prefix = group.replace("-", "_") + "_"
    match = _GET_NAME.fullmatch(op_id[len(prefix):] if op_id.startswith(prefix) else op_id)
    assert match is not None
    stem, verb, number = match.groups()
    command = "-".join(word for word in (stem and stem.replace("_", "-"), _VERBS[verb], number) if word)

    fn = getattr(cls, op_id)
    hints = typing.get_type_hints(fn, include_extras=True)
    params = []
    for name, p in inspect.signature(fn).parameters.items():
        if name == "self" or name.startswith("_"):
            continue
        kind, many, help_ = _classify(hints[name])
        params.append(Param(name, kind, many, p.default is inspect.Parameter.empty, help_))

    doc = OP_DOCS.get(op_id) or (inspect.getdoc(fn) or "").partition("\n")[0]
    return Operation(op_id, group, command, cls, tuple(params), doc)


def _classify(tp: Any, many: bool = False, help_: str = "") -> Tuple[ParamKind, bool, str]:
    origin = typing.get_origin(tp)
    if origin is typing.Annotated:
        base, *meta = typing.get_args(tp)
        for m in meta:
            help_ = help_ or (getattr(m, "description", None) or "")
        return _classify(base, many, help_)
    if origin in _UNION_TYPES:
        args = [a for a in typing.get_args(tp) if a is not type(None)]
        if len(args) == 1:
            return _classify(args[0], many, help_)
        bases = {_classify(a)[0] for a in args}
        return (ParamKind.NUMBER if bases == {ParamKind.INT, ParamKind.NUMBER} else ParamKind.OTHER), many, help_
    if origin is list:
        return _classify(typing.get_args(tp)[0], True, help_)
    return _BASE_KINDS.get(tp, ParamKind.OTHER), many, help_
