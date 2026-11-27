# mini-agent

![CI](https://github.com/JH-ustc/mini-agent/actions/workflows/ci.yml/badge.svg)

A minimal Python agent project skeleton managed with [uv](https://docs.astral.sh/uv/).

## Requirements

- Python 3.12+
- uv

## Quick start

```bash
uv sync
uv run mini-agent
uv run mini-agent --version
uv run mini-agent --list-tools
uv run mini-agent --list-tools --json
uv run mini-agent --run-tool echo hi
uv run python -m mini_agent
uv run pytest
```

The entry point is `src/mini_agent/__init__.py` and currently prints `Hello from mini-agent!`.
`--version` prints the installed package version, `--list-tools` prints the tools registered
with the default agent (`--json` makes that machine-readable), and `--run-tool NAME` invokes
one of them with the trailing arguments. The `__main__.py` module makes `python -m mini_agent`
work the same way. `tests/test_smoke.py` covers the greeting and `--version` paths,
`tests/test_cli.py` covers help, usage errors, `--list-tools` (text and JSON) and `--run-tool`,
and `tests/test_agent.py` covers the registry.

## Tools

`src/mini_agent/agent.py` holds the first agent primitives: a frozen `Tool` dataclass, which
validates its name and description on construction, and a `ToolRegistry` that rejects duplicate
names, offers `unregister()`, and reports the known names when a lookup fails.
`build_default_registry()` returns the tools shipped with the skeleton: `echo`, which returns
its input unchanged, and `upper`, which uppercases it.

## Project layout

```text
.
├── pyproject.toml
├── .python-version
├── .github/workflows/ci.yml
├── src/mini_agent/
│   ├── __init__.py
│   ├── __main__.py
│   └── agent.py
└── tests/
    ├── test_agent.py
    ├── test_cli.py
    └── test_smoke.py
```

## Status

Early skeleton (W1D1). Agent functionality will be added incrementally.
GitHub Actions runs the test suite on every push to `main` and on pull requests.
