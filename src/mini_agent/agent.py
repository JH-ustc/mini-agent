"""Minimal agent primitives: tools and their registry."""

from collections.abc import Callable
from dataclasses import dataclass

__all__ = ["Tool", "ToolRegistry", "build_default_registry"]


@dataclass(frozen=True)
class Tool:
    """A named callable the agent is allowed to invoke."""

    name: str
    description: str
    func: Callable[..., str]

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("tool name must not be empty")
        if any(char.isspace() for char in self.name):
            raise ValueError(f"tool name must not contain whitespace: {self.name!r}")
        if not self.description.strip():
            raise ValueError(f"tool {self.name!r} must have a description")

    def __call__(self, *args: object, **kwargs: object) -> str:
        """Invoke the underlying function."""
        return self.func(*args, **kwargs)


class ToolRegistry:
    """Ordered collection of tools, addressable by name."""

    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        """Add tool, rejecting names that are already taken."""
        if tool.name in self._tools:
            raise ValueError(f"tool already registered: {tool.name}")
        self._tools[tool.name] = tool

    def get(self, name: str) -> Tool:
        """Return the tool called name or raise KeyError."""
        try:
            return self._tools[name]
        except KeyError:
            raise self._unknown(name) from None

    def unregister(self, name: str) -> Tool:
        """Remove the tool called name, returning it, or raise KeyError."""
        try:
            return self._tools.pop(name)
        except KeyError:
            raise self._unknown(name) from None

    def _unknown(self, name: str) -> KeyError:
        """Build the KeyError listing the currently registered names."""
        known = ", ".join(self._tools) or "<none>"
        return KeyError(f"unknown tool: {name} (known: {known})")

    def tools(self) -> tuple[Tool, ...]:
        """Return the registered tools in registration order."""
        return tuple(self._tools.values())

    def names(self) -> tuple[str, ...]:
        """Return the registered tool names in registration order."""
        return tuple(self._tools)

    def __len__(self) -> int:
        return len(self._tools)

    def __contains__(self, name: object) -> bool:
        return name in self._tools


def _echo(text: str = "") -> str:
    return text


def _upper(text: str = "") -> str:
    return text.upper()


def build_default_registry() -> ToolRegistry:
    """Return a registry holding the tools shipped with the skeleton."""
    registry = ToolRegistry()
    registry.register(
        Tool(name="echo", description="Return the given text unchanged.", func=_echo)
    )
    registry.register(
        Tool(name="upper", description="Return the given text uppercased.", func=_upper)
    )
    return registry
