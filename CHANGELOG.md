# Changelog

## Unreleased

- Add `--version` to the CLI and a `python -m mini_agent` entry point.
- Add a smoke test for the `mini-agent` entry point and wire `pytest` into the dev workflow.
- Cover the CLI help and usage-error paths in tests.
- Add a GitHub Actions workflow that runs the test suite on pushes and pull requests.
- Add a / pair and a  flag that prints the default registry.

## 0.1.0 - 2026-09-29

- Initial project skeleton with `uv` and the `mini-agent` entry point.
