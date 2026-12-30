# ZPX

[![License: MIT](https://img.shields.io/badge/license-MIT-black.svg)](LICENSE)

## Scope & invariant
ZPX (`zpx-lang`) is an experimental interpreted programming language/runtime project (Python implementation) with CLI entrypoint `zpx`. Core invariant (as implemented in this repo): source is parsed/evaluated by the in-repo interpreter/tooling; correctness claims should be tied to the included tests/CI workflows, not to “self-hosting/full-stack” marketing phrasing.

## Assumes / Guarantees / Non-Goals
| | |
|---|---|
| **Assumes** | Python >=3.10 (per `pyproject.toml`). Users run via source/installed package CLI (`zpx = src.cli:main`). |
| **Guarantees** | Repository includes interpreter/runtime source (`src/`), stdlib (`lib/`), examples, docs, tests, benchmarks, self-host artifacts, wasm/vscode-extension/registry subprojects, and CI workflow definitions. Pytest-style test files exist under `tests/` (212 `def test_` markers counted statically in this pass). |
| **Non-goals** | Not a formally verified language/compiler. Not a production-stability guarantee. No claim that all subsystems (wasm, extension, registry, self-host, zpx-os, benchmarks) have equal maturity or CI coverage without checking each workflow/job. |

## Verification & how to reproduce
```sh
# install (local dev)
pip install -e .

# run tests (pytest is the expected runner; confirm locally if pytest is installed)
pytest -q
```

CI/workflows present in repo (`.github/workflows/`): `test.yml`, `benchmarks.yml`, `deploy-docs.yml`, `publish-extension.yml` (contents not fully audited in this pass).

Evidence checked: `pyproject.toml`, `LICENSE`, `src/`, `tests/` (names + static test-marker count), `docs/`, `examples/`, workflows directory listing.

## Known failure modes & what still breaks
- Large surface area (language, CLI, stdlib, self-host, wasm, editor extension, registry) increases drift risk between docs, tests, and behavior.
- Static marker count is not the same as executed/passing tests; some tests may be skipped/parametrized/environment-dependent.
- Performance/“token-efficient”/AI-native claims are not benchmark-verified in this pass.
- Self-hosting/compatibility boundaries need explicit spec tests per feature.

## Status & license
- **Status:** Alpha/experimental (per `pyproject` classifier: Development Status :: 3 - Alpha).
- **License:** MIT (`LICENSE`).

## Unverified claims to flag
- Profile/older README claim “248 tests on Python 3.10–3.12”: not re-verified by execution; static marker count in `tests/` was 212 in this pass.
- “Self-hosting/full-stack/120+ builtins/no imports/no build step” are product claims not fully validated here.
- CI workflow semantics (what runs on which Python versions, required checks) were not fully audited.