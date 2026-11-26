# mini-agent

![CI](https://github.com/JH-ustc/mini-agent/actions/workflows/ci.yml/badge.svg)

A minimal Python agent project skeleton managed with [uv](https://docs.astral.sh/uv/).

## Requirements

- Python 3.12+
- uv

## Quick start



The entry point is  and currently prints .
 prints the installed package version,  prints the tools registered
with the default agent, and the  module makes  work the
same way.  covers the greeting and version paths, while
 covers help, usage errors and .

## Tools

 holds the first agent primitives: a frozen  dataclass and a
 that rejects duplicate names and reports the known names when a lookup fails.
 returns the tools shipped with the skeleton — today just ,
a placeholder that returns its input unchanged.

## Project layout



## Status

Early skeleton (W1D1). Agent functionality will be added incrementally.
GitHub Actions runs the test suite on every push to  and on pull requests.
