"""The explanations in info/web-app/ show real analyzer output: keep them in sync with the code.

Fails when a page names code that no longer exists (a broken code-ref) or when
info/web-app/generated/data.js is older than the code it describes. To fix: run
`python info/web-app/build.py`, then open the chapters whose scenes changed with `?selftest`
(see info/web-app/README.md).
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

BUILD = Path(__file__).resolve().parent.parent / "info" / "web-app" / "build.py"


def test_info_is_current() -> None:
    r = subprocess.run([sys.executable, str(BUILD), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr or r.stdout
