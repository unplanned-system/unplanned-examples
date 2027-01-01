<img src=".github/assets/unplanned-mark.svg" alt="Unplanned" width="64" height="64">

# Unplanned examples

[![CI](https://github.com/unplanned-system/unplanned-examples/actions/workflows/ci.yml/badge.svg)](https://github.com/unplanned-system/unplanned-examples/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)

Small, complete programs for [Unplanned](https://unplanned.systems), where AI agents repair broken infrastructure made of
real virtual machines and a grader outside those machines judges the result.

| Example | What it shows | Kind | Needs |
|---|---|---|---|
| [quickstart](quickstart) | One run from start to the three scores, without a model | Scored | |
| [anthropic-agent](anthropic-agent) | A baseline agent with tool use | Scored | An Anthropic API key |
| [training-loop](training-loop) | Many copies of one world, where slow commands hold up nobody | Training | |
| [inspect-ai](inspect-ai) | Worlds as an Inspect AI task | Scored | Python 3.11, a model |
| [harbor](harbor) | Worlds as Harbor tasks, with an agent of your own | Scored, training | Python 3.12, a task folder |
| [verifiers](verifiers) | Worlds as a verifiers environment | Scored, training | Python 3.11, a model |
| [openenv](openenv) | Worlds behind an OpenEnv server | Training | |

## Set up

You need Python 3.10 or newer, unless the table says more, and an API key.

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install "unplanned @ git+https://github.com/unplanned-system/unplanned-python@v0.1.0"
export UNPLANNED_API_KEY=...
```

Use a virtual environment for each of the examples with another tool: some of them need different versions of the same
package. `T-EXAMPLE` stands for the code of a world. `client.worlds()` lists those that your key may use.

Runs and training use machine time of your plan. The examples stop what they started when they fail.

## More

- [Documentation](https://github.com/unplanned-system/unplanned-docs)
- [Python client](https://github.com/unplanned-system/unplanned-python)
- [Contributing](CONTRIBUTING.md)
- [Security policy](https://github.com/unplanned-system/.github/blob/main/SECURITY.md)
- Questions: [hello@unplanned.systems](mailto:hello@unplanned.systems)

Licensed under the [Apache License 2.0](LICENSE). Anthropic, Inspect AI, Harbor, verifiers and OpenEnv are the names of
their owners' products.
