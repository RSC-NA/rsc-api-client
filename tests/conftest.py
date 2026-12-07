from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Tuple

import pytest

import rscapi.api_client

ROOT = Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / "openapi" / "openapi.json").read_text(encoding="utf-8"))
SERVER = SPEC["servers"][0]["url"]
SPEC_GET_OPS = {
    re.sub(r"_(\d+)$", r"\1", item["get"]["operationId"]): (path, item["get"])
    for path, item in SPEC["paths"].items()
    if "get" in item
}


@pytest.fixture(autouse=True)
def _no_ambient_settings(monkeypatch):
    for var in ("RSC_API_KEY", "RSC_STAGING_API_KEY", "RSC_API_HOST"):
        monkeypatch.delenv(var, raising=False)


@dataclass
class Request:
    method: str
    url: str
    headers: Dict[str, Any]


@dataclass
class FakeResponse:
    status: int
    content_type: str
    body: bytes
    url: str
    reason: str = "OK"

    @property
    def headers(self) -> Dict[str, str]:
        return {"Content-Type": self.content_type}

    async def read(self) -> bytes:
        return self.body


Responder = Callable[[str], Tuple[int, str, bytes]]


@dataclass
class Transport:
    """Stands in for the network below the generated client; records every request it is sent."""

    requests: List[Request] = field(default_factory=list)
    respond: Responder = lambda url: (200, "application/json", b"{}")


@pytest.fixture
def transport(monkeypatch) -> Transport:
    fake = Transport()

    async def call_api(self, method, url, header_params=None, body=None, post_params=None,
                       _request_timeout=None):
        fake.requests.append(Request(method, url, dict(header_params or {})))
        status, content_type, payload = fake.respond(url)
        return SimpleNamespace(response=FakeResponse(status, content_type, payload, url))

    monkeypatch.setattr(rscapi.api_client.ApiClient, "call_api", call_api)
    return fake
