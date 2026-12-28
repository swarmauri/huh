# huh

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/huh"><img src="https://github.com/swarmauri/huh/blob/master/docs/assets/project-logo.png?raw=true" alt="Huh logo: a question bubble with terminal and branching symbols" width="300"></a></p>
<p align="center"><strong>huh</strong></p>
<p align="center">A portable skill for deeper coding-agent explanations</p>
<p align="center">
<a href="https://pypi.org/project/huh/"><img alt="pypi: huh unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=huh%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/pyproject.toml"><img alt="Python: &gt;=3.12" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.12&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/pyproject.toml"><img alt="Layer: 070-facade" src="https://img.shields.io/static/v1?label=Layer&amp;message=070-facade&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/README.md#lifecycle-and-migration"><img alt="Lifecycle: experimental" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=experimental&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/huh/"><img alt="pypi downloads: huh: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=huh%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/README.md"><img alt="README hits: huh" src="https://hits.sh/github.com/swarmauri/huh/pkgs/070-facade/huh/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/README.md"><img alt="README standards: Package guide" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=Package%20guide&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/tests/test_huh.py"><img alt="Tests: Test source" src="https://img.shields.io/static/v1?label=Tests&amp;message=Test%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/README.md"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/huh/blob/master/.github/monorepo.toml"><img alt="Governance: Repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=Repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/tests/test_huh.py"><img alt="Evidence: Verification source" src="https://img.shields.io/static/v1?label=Evidence&amp;message=Verification%20source&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Huh is a small portable coding-agent skill. Say `huh` or `huh?` after a confusing answer to request a deeper explanation.

### Why This Package

The same skill instructions work across compatible coding agents without a service, API key, or runtime dependency.

### When to Use

Use Huh when an agent's previous response is unclear, incomplete, overly technical, or surprising.

### Features

One canonical Markdown skill, portable plugin manifests for Codex and Claude Code, and a Python export helper.

### Non-Goals

Huh does not run tools, call external models, modify code, or replace host-agent permission controls.

---

## Getting Started

### Prerequisites

Use Python 3.12 or later.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`huh` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`huh` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`huh` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/huh
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [examples/quick_start.py](https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/examples/quick_start.py).

```python
from huh import skill_text

assert "name: huh" in skill_text()
print(skill_text())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The canonical instructions are printed from the installed Python package.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [examples/usage.py](https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/examples/usage.py).

```python
from pathlib import Path
from tempfile import TemporaryDirectory

from huh import export_plugin

with TemporaryDirectory() as tmp:
    plugin = export_plugin(Path(tmp) / "huh")
    assert (plugin / "skills/huh/SKILL.md").is_file()
    print("Exported portable plugin")
```
<!-- readme-standards:end example.usage -->

### Configuration

Use the plugin directory directly with a compatible host, or run `huh export ./huh-plugin` after installing the candidate wheel. Export refuses to overwrite an existing directory. The project is not yet published to PyPI.

### Error Handling

If the host does not auto-select the skill when you say `huh`, invoke the installed skill explicitly. The exact invocation varies by host.

### Best Practices

Keep the skill selected only for explanatory follow-ups; do not use it as permission for new actions.

---

## Package Boundary

### What It Owns

This directory owns the Python distribution, its public module, and its tests.

### Public API and Import Surfaces

Use `huh.skill_text()` or `huh.export_plugin(Path(...))`. Run `huh skill` to print the skill, or `huh export <new-directory>` to export the portable package.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `console_scripts` → `huh` → `huh.__main__:main`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The package requires only the Python standard library.

### Protocol Consumers

Codex and Claude Code consume plugin manifests and the canonical `skills/huh/SKILL.md`. Other compatible hosts can import the Markdown skill directly.

### Extensions

Keep one canonical skill; add compatibility manifests only when needed by a host.

---

## Operations and Readiness

### Operational Requirements

Install the distribution into the interpreter that will import it.

### Health and Observability

The export and manifest tests check the exact portable payload. Model behavior depends on the host and has not yet been live-qualified.

### Security and Resource Limits

Huh has no network, subprocess, MCP server, secret, or background service requirement.

### Compatibility

The Python requirement lives in the package manifest.

---

## Verification

### Tests

Run the package-owned tests against the installed distribution.

### Certification Status

Certification begins when release proof has been collected in the workspace registry.

### Evidence

Package tests verify the skill instructions, manifest versions, complete export, and no overwrite; no host-agent invocation is asserted.

---

## FAQ

### Why

The name is the natural-language trigger: one short expression asks an agent to clarify its previous answer.

### How

Synchronize the workspace with `uv sync --locked --package huh` to develop this member.

### When

Run the package tests when you change its source or distribution metadata.

---

## Documentation and Related Packages

### More Documentation

See the [workspace guide](../../../README.md) for repository-level commands.

### Related Packages

See the [workspace index](../../../index.toml) for other package members.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: huh](https://pypi.org/project/huh/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Open a pull request with changes and package-owned tests.

### Development Setup

Synchronize the locked workspace and run the package tests.

### Notes for Maintainers

Keep distribution metadata and installed examples current as the public interface evolves.

---

## Governance

### Ownership and Decision Making

The repository Code Owners review decisions about the package.

### Standards and Policies

The package follows the repository governance profile and package-guide policy.

### Lifecycle and Migration

Record public interface changes and migration instructions here as the package evolves.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/huh/blob/master/pkgs/070-facade/huh/NOTICE) for attribution.
<!-- readme-standards:end notices -->
