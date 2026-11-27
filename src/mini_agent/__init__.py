"""Command-line entry point for mini-agent."""

import argparse
from importlib.metadata import PackageNotFoundError, version

from mini_agent.agent import ToolRegistry, build_default_registry

__all__ = ["build_parser", "main"]


def _package_version() -> str:
    try:
        return version("mini-agent")
    except PackageNotFoundError:  # pragma: no cover - only when imported from source
        return "0.0.0"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mini-agent",
        description="A minimal Python agent skeleton.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {_package_version()}",
    )
    parser.add_argument(
        "--list-tools",
        action="store_true",
        help="list the tools registered with the default agent and exit",
    )
    return parser


def format_tools(registry: ToolRegistry) -> str:
    """Render registry as one name  description line per tool."""
    tools = registry.tools()
    if not tools:
        return "(no tools registered)"
    width = max(len(tool.name) for tool in tools)
    return "\n".join(f"{tool.name:<{width}}  {tool.description}" for tool in tools)


def main(argv: list[str] | None = None) -> None:
    """Run the mini-agent command line."""
    args = build_parser().parse_args(argv)
    if args.list_tools:
        print(format_tools(build_default_registry()))
        return
    print("Hello from mini-agent!")
