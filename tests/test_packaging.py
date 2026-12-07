import re

from .conftest import ROOT


def test_pyproject_declares_the_rsc_console_script():
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    tables = {chunk.partition("]")[0]: chunk for chunk in re.split(r"^\[", pyproject, flags=re.M)}
    assert "project.scripts" in tables, "pyproject.toml has no [project.scripts] table"
    assert re.search(r'^rsc = "rscapi\.cli:main"$', tables["project.scripts"], re.M), "rsc entry point missing"
