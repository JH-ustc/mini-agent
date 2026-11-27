"""Tests for the tool registry."""

import pytest

from mini_agent.agent import Tool, ToolRegistry, build_default_registry


def _tool(name: str = "noop") -> Tool:
    return Tool(name=name, description="does nothing", func=lambda: "ok")


def test_register_and_lookup_preserves_order() -> None:
    registry = ToolRegistry()
    registry.register(_tool("a"))
    registry.register(_tool("b"))

    assert registry.names() == ("a", "b")
    assert len(registry) == 2
    assert "a" in registry
    assert registry.get("b").name == "b"


def test_duplicate_name_is_rejected() -> None:
    registry = ToolRegistry()
    registry.register(_tool("dup"))

    with pytest.raises(ValueError, match="already registered: dup"):
        registry.register(_tool("dup"))


def test_unknown_tool_lists_known_names() -> None:
    registry = ToolRegistry()
    registry.register(_tool("a"))

    with pytest.raises(KeyError, match=r"unknown tool: missing \(known: a\)"):
        registry.get("missing")


def test_unknown_tool_with_empty_registry_says_none() -> None:
    with pytest.raises(KeyError, match=r"\(known: <none>\)"):
        ToolRegistry().get("anything")


def test_tool_is_callable_through_registry() -> None:
    registry = build_default_registry()
    echo = registry.get("echo")

    assert echo("hi") == "hi"
    assert echo("hi") == registry.get("echo").func("hi")


def test_unregister_removes_and_returns_tool() -> None:
    registry = ToolRegistry()
    tool = _tool("gone")
    registry.register(tool)

    assert registry.unregister("gone") is tool
    assert "gone" not in registry
    assert len(registry) == 0


def test_unregister_unknown_tool_lists_known_names() -> None:
    registry = ToolRegistry()
    registry.register(_tool("a"))

    with pytest.raises(KeyError, match=r"unknown tool: missing \(known: a\)"):
        registry.unregister("missing")


@pytest.mark.parametrize("name", ["", "has space", "tab\tname"])
def test_tool_name_must_be_non_empty_single_token(name: str) -> None:
    with pytest.raises(ValueError, match=r"tool name"):
        Tool(name=name, description="does nothing", func=lambda: "ok")


def test_tool_description_must_not_be_blank() -> None:
    with pytest.raises(ValueError, match=r"must have a description"):
        Tool(name="blank", description="   ", func=lambda: "ok")


def test_default_registry_ships_echo_and_upper() -> None:
    registry = build_default_registry()

    assert registry.names() == ("echo", "upper")
    assert registry.get("upper")("hi") == "HI"
