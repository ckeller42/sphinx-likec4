"""The documented Node minimum must match what the pinned likec4 requires.

Dependabot bumps the pin on its own, and likec4 raises ``engines.node`` in minor releases.
"""
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

from sphinx_likec4 import DEFAULT_LIKEC4_VERSION

REPO = Path(__file__).parent.parent
NPM = shutil.which("npm")
FILES = ["README.md", "docs/quickstart.md", "docs/configuration.md", "llms.txt",
         "skills/sphinx-likec4/SKILL.md", "src/sphinx_likec4/_runner.py"]


@pytest.fixture(scope="module")
def required_node():
    if NPM is None:
        pytest.skip("npm not available")
    out = subprocess.run([NPM, "view", f"likec4@{DEFAULT_LIKEC4_VERSION}", "engines", "--json"],
                         capture_output=True, encoding="utf-8", check=True, timeout=60).stdout
    # an unexpected range syntax must fail here, not pass unnoticed
    return re.fullmatch(r">=\s*(\d+\.\d+)\.\d+", json.loads(out)["node"]).group(1)


@pytest.mark.parametrize("name", FILES)
def test_documented_node_minimum_matches_pin(name, required_node):
    text = (REPO / name).read_text(encoding="utf-8")
    documented = re.findall(r"node\s*(?:≥|>=)\s*(\d+(?:\.\d+)*)", text, re.IGNORECASE)
    assert documented, f"{name} no longer states a Node minimum"
    assert set(documented) == {required_node}, (
        f"likec4 {DEFAULT_LIKEC4_VERSION} needs node >= {required_node}: update {name}")
