# GitHub Workflow Lab

A hands-on engineering lab demonstrating reliable GitHub repository workflows, automated quality checks, pull request practices, and maintainable project documentation.

[![CI](https://github.com/Shreyansh-code-gif/github-workflow-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/Shreyansh-code-gif/github-workflow-lab/actions/workflows/ci.yml)

## What this repository demonstrates

- GitHub Actions CI on pushes, pull requests, and manual runs.
- A Python version matrix with automated linting and tests.
- Least-privilege workflow permissions, concurrency control, and SHA-pinned actions.
- Pull request and issue templates for structured collaboration.
- Dependabot updates for Python and GitHub Actions dependencies.
- Practical CI troubleshooting and contribution documentation.

## Lab project: Release Metadata Validator

The first project is a lightweight command-line tool that validates JSON metadata for a GitHub-style release. It checks a semantic-version tag, a non-empty release name, and optional field types. It has no runtime third-party dependencies.

### Requirements

- Python 3.11 or newer

### Setup

```bash
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install the package and development tools:

```bash
python -m pip install -e ".[dev]"
```

### Run the validator

```bash
validate-release sample-release.json
```

You can also run it as a module:

```bash
python -m release_validator sample-release.json
```

Exit codes: `0` means valid metadata, `1` means validation failed, and `2` means the input file could not be read or parsed.

### Run checks locally

```bash
pytest
ruff check .
```

## Repository structure

```text
.
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── workflows/ci.yml
│   ├── dependabot.yml
│   └── pull_request_template.md
├── docs/
│   ├── CI_ARCHITECTURE.md
│   ├── CI_EXERCISE.md
│   ├── RELEASE_METADATA_FORMAT.md
│   ├── TROUBLESHOOTING.md
│   └── WORKFLOW_GUIDE.md
├── src/release_validator/
├── tests/
├── .editorconfig
├── .gitattributes
├── .python-version
├── CONTRIBUTING.md
├── LICENSE
├── SECURITY.md
└── pyproject.toml
```

## Contribution workflow

Create a focused branch, make a tested change, and open a pull request against `main`. CI runs on the pull request. Review the diff and checks before merging. See [CONTRIBUTING.md](CONTRIBUTING.md), the [workflow guide](docs/WORKFLOW_GUIDE.md), the [CI architecture](docs/CI_ARCHITECTURE.md), the [failure/recovery exercise](docs/CI_EXERCISE.md), and the [metadata contract](docs/RELEASE_METADATA_FORMAT.md).

## Security notes

The CI workflow uses `contents: read` and does not require secrets. Never commit personal access tokens, API keys, passwords, `.env` files, or private customer data. See [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
