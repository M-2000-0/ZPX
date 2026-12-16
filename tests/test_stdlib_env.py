"""Regression tests for the `env` builtin used by lib/*.zpx.

Regression: lib/db.zpx and lib/deploy.zpx call `env(...)` to read
deployment-platform variables, but `env` was never registered as a builtin,
so running either library raised `NameError: 'env' is not defined`.
`env()` is now registered in `make_zpx_builtins()` (src/values.py).
"""

import os
import subprocess
import sys
import tempfile

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.values import make_zpx_builtins

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZPX_CMD = [sys.executable, "-m", "src"]


def test_env_builtin_registered():
    """`env` must exist as a builtin (regression: it was missing)."""
    env = make_zpx_builtins()
    assert "env" in env.store


def test_env_builtin_returns_default_when_unset(monkeypatch):
    monkeypatch.delenv("ZPX_TEST_UNSET_VAR", raising=False)
    env = make_zpx_builtins()
    assert env.store["env"].fn("ZPX_TEST_UNSET_VAR", "fallback") == "fallback"


def test_env_builtin_reads_value(monkeypatch):
    monkeypatch.setenv("ZPX_TEST_ENV_VAR", "hello")
    env = make_zpx_builtins()
    assert env.store["env"].fn("ZPX_TEST_ENV_VAR") == "hello"


def _run_lib(name):
    """Run a lib/*.zpx file in an isolated temp cwd.

    The cwd is temporary so any file the library creates (e.g. app.db) does
    not leak into the repository. Database env vars are cleared so the run
    is deterministic.
    """
    path = os.path.join(PROJECT_ROOT, "lib", name)
    env = os.environ.copy()
    env["PYTHONPATH"] = PROJECT_ROOT + os.pathsep + env.get("PYTHONPATH", "")
    for var in ("DATABASE_URL", "DATABASE_PATH"):
        env.pop(var, None)
    with tempfile.TemporaryDirectory() as tmpdir:
        return subprocess.run(
            ZPX_CMD + ["run", path],
            capture_output=True,
            text=True,
            cwd=tmpdir,
            env=env,
        )


@pytest.mark.parametrize("name", ["db.zpx", "deploy.zpx"])
def test_lib_files_load_without_error(name):
    """lib files that call env() must load (regression: NameError: env)."""
    result = _run_lib(name)
    assert result.returncode == 0, result.stderr
    assert "NameError" not in result.stderr
