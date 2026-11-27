# Contributing

## Development setup

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

```bash
uv sync
uv run mini-agent
```

## Running the checks

```bash
uv run ruff check .                        # lint and import order
uv run pytest                              # full suite; no network or services needed
uv run mini-agent --help
uv run mini-agent --list-tools
uv run mini-agent --list-tools --json
uv run mini-agent --run-tool echo hi
```

The suite passes on a clean checkout. CI (`.github/workflows/ci.yml`) runs
`uv sync --locked`, `uv run ruff check .` and `uv run pytest` on every push to `main`
and on every pull request.

## Pull requests

- Keep changes small and focused.
- Add or update tests for behaviour changes.
- Update `CHANGELOG.md` under `Unreleased` for user-visible changes.
- Make sure `uv run pytest` passes before opening a PR.
