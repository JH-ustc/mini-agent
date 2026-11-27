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
    parser.add_argument(
        "--run-tool",
        metavar="NAME",
        help="run the named tool with the trailing arguments and exit",
    )
    parser.add_argument(
        "tool_args",
        nargs="*",
        metavar="ARG",
        help="arguments forwarded to the --run-tool command",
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
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.run_tool and args.list_tools:
        parser.error("--run-tool and --list-tools are mutually exclusive")
    if args.tool_args and not args.run_tool:
        parser.error("unexpected arguments without --run-tool")
    if args.run_tool:
        registry = build_default_registry()
        try:
            tool = registry.get(args.run_tool)
        except KeyError as exc:
            parser.error(exc.args[0])
        print(tool(*args.tool_args))
        return
    if args.list_tools:
        print(format_tools(build_default_registry()))
        return
    print("Hello from mini-agent!")
