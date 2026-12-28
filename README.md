# huh

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/huh"><img src="https://github.com/swarmauri/huh/blob/master/docs/assets/project-logo.png?raw=true" alt="Huh logo: a question bubble with terminal and branching symbols" width="300"></a></p>
<p align="center"><strong>huh</strong></p>
<p align="center">A lightweight cross-agent skill for deeper explanations</p>
<p align="center">
<a href="https://github.com/swarmauri/huh/blob/master/pyproject.toml"><img alt="Workspace: uv" src="https://img.shields.io/static/v1?label=Workspace&amp;message=uv&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/huh/blob/master/pyproject.toml"><img alt="Workspace Python: &gt;=3.12" src="https://img.shields.io/static/v1?label=Workspace%20Python&amp;message=%3E%3D3.12&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/huh/blob/master/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/huh/blob/master/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#packages">Packages</a> · <a href="#development-setup">Development Setup</a> · <a href="#validation">Validation</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license-and-attribution">License and Attribution</a></p>
<!-- readme-standards:end branding -->

---

## Overview

A lightweight cross-agent skill for deeper explanations.

When a coding agent gives a confusing answer, reply **huh** or **huh?**. Huh asks the agent to explain the relevant statement in plain language, show why and how it works, give a concrete example, and distinguish evidence from assumptions. No network, tool execution, or code changes are needed.

The portable plugin is in [the package source](pkgs/070-facade/huh/src/huh/plugin). Use that directory with a compatible local plugin loader or copy its SKILL.md into the host's skills directory. After installing a built candidate wheel, "huh export ./huh-plugin" creates a standalone plugin directory. PyPI publication is not yet authorized.

---

## Packages

<!-- readme-standards:begin workspace.members -->
| Member | Purpose | README | Registry |
| --- | --- | --- | --- |
| huh | A portable skill for deeper coding-agent explanations | [README](https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/README.md) | — |
<!-- readme-standards:end workspace.members -->

[huh](pkgs/070-facade/huh/README.md): zero-runtime-dependency skill package and export helper. See the [repository index](index.toml).

---

## Development Setup

Install Python 3.12 and uv, then run `uv sync --locked` from the repository root.

---

## Validation

Run `uv run --locked pytest`, `uv run --locked ruff check .`, and `uv run --locked ty check`.

---

## Contributing

Open a pull request with tests for the behavior you changed.

---

## Governance

The [package index](index.toml) records workspace membership. The [SSOT registry](.ssot/registry.json) records governance and release evidence.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/huh/blob/master/LICENSE).
<!-- readme-standards:end license -->

[Apache License 2.0](LICENSE)

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/huh/blob/master/NOTICE) for attribution.
<!-- readme-standards:end notices -->

See [NOTICE](NOTICE) for attribution.
