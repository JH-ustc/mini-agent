# Changelog

## Unreleased

- Add `--version` to the CLI and a `python -m mini_agent` entry point.
- Add a smoke test for the `mini-agent` entry point and wire `pytest` into the dev workflow.
- Cover the CLI help and usage-error paths in tests.
- Add a GitHub Actions workflow that runs the test suite on pushes and pull requests.
- Add a `Tool` / `ToolRegistry` pair and a `--list-tools` flag that prints the default registry.
- Restore the inline code spans and examples dropped from `README.md` and `CHANGELOG.md`, and
  document `--list-tools` plus the current project layout.
- Fix `--list-tools` printing a blank line when the registry has no tools.
- Add `ToolRegistry.unregister()` and validate `Tool` names and descriptions on construction.
- Add `--run-tool NAME [ARG ...]` for invoking a registered tool from the shell.
- Add `--json` to `--list-tools` for machine-readable output.
- Expand `CONTRIBUTING.md` with the checks to run locally and what CI does.
- Add an `upper` tool so `--run-tool` has a second command beyond `echo`.
- Add ruff (`B`, `E`, `F`, `I`, `UP`) and run it in CI before the tests.

## 0.1.0 - 2026-09-29

- Initial project skeleton with `uv` and the `mini-agent` entry point.
