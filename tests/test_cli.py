"""Tests for the command-line parser contract."""

import pytest

from mini_agent import build_parser, main


def test_parser_metadata() -> None:
    parser = build_parser()
    assert parser.prog == "mini-agent"
    assert parser.description == "A minimal Python agent skeleton."


def test_help_exits_zero_and_lists_version_flag(capsys) -> None:
    with pytest.raises(SystemExit) as excinfo:
        build_parser().parse_args(["--help"])

    assert excinfo.value.code == 0
    out = capsys.readouterr().out
    assert "usage: mini-agent" in out
    assert "--version" in out
    assert "--list-tools" in out


def test_unknown_argument_exits_with_usage_error(capsys) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["--does-not-exist"])

    assert excinfo.value.code == 2
    err = capsys.readouterr().err
    assert "unrecognized arguments" in err


def test_list_tools_prints_registry_and_skips_greeting(capsys) -> None:
    main(["--list-tools"])

    out = capsys.readouterr().out
    assert "echo" in out
    assert "upper" in out
    assert "Return the given text unchanged." in out
    assert "Hello from mini-agent!" not in out

def test_format_tools_on_empty_registry_says_none() -> None:
    from mini_agent import format_tools
    from mini_agent.agent import ToolRegistry

    assert format_tools(ToolRegistry()) == "(no tools registered)"


def test_run_tool_forwards_arguments(capsys) -> None:
    main(["--run-tool", "echo", "hello"])

    assert capsys.readouterr().out == "hello\n"


def test_run_tool_defaults_to_empty_input(capsys) -> None:
    main(["--run-tool", "echo"])

    assert capsys.readouterr().out == "\n"


def test_run_tool_unknown_name_exits_with_usage_error(capsys) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["--run-tool", "missing"])

    assert excinfo.value.code == 2
    assert "unknown tool: missing (known: echo, upper)" in capsys.readouterr().err


def test_arguments_without_run_tool_exit_with_usage_error(capsys) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["hello"])

    assert excinfo.value.code == 2
    assert "unexpected arguments without --run-tool" in capsys.readouterr().err


def test_run_tool_and_list_tools_are_mutually_exclusive(capsys) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["--run-tool", "echo", "--list-tools"])

    assert excinfo.value.code == 2
    assert "mutually exclusive" in capsys.readouterr().err


def test_list_tools_json_round_trips(capsys) -> None:
    import json

    main(["--list-tools", "--json"])

    assert json.loads(capsys.readouterr().out) == [
        {"name": "echo", "description": "Return the given text unchanged."},
        {"name": "upper", "description": "Return the given text uppercased."},
    ]


def test_json_without_list_tools_exits_with_usage_error(capsys) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["--json"])

    assert excinfo.value.code == 2
    assert "--json requires --list-tools" in capsys.readouterr().err


def test_run_tool_with_too_many_arguments_exits_with_usage_error(capsys) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["--run-tool", "echo", "a", "b"])

    assert excinfo.value.code == 2
    err = capsys.readouterr().err
    assert "cannot run tool 'echo'" in err
    assert "too many positional arguments" in err


def test_run_tool_upper_uppercases(capsys) -> None:
    main(["--run-tool", "upper", "hello"])

    assert capsys.readouterr().out.strip() == "HELLO"
