# CI Architecture

## Trigger and execution flow

```mermaid
flowchart TD
    A[Push to main / Pull request to main / Manual dispatch] --> B[GitHub Actions: CI]
    B --> C{Python version matrix}
    C --> D[Python 3.11]
    C --> E[Python 3.13]
    C --> F[Python 3.15]
    D --> G[Checkout repository]
    E --> G
    F --> G
    G --> H[Set up Python and pip cache]
    H --> I[Install project and dev tools]
    I --> J[Ruff lint]
    J --> K[Pytest suite]
    K --> L{All matrix jobs green?}
    L -->|Yes| M[Ready for human review]
    L -->|No| N[Inspect failed job and fix branch]
```

## Design decisions

| Decision | Reason |
| --- | --- |
| `pull_request` targeting `main` | Validate proposed changes before merge. |
| Python matrix: 3.11, 3.13, 3.15 | Cover an older supported release, a mature release, and the latest stable series. |
| `contents: read` | CI only checks out and tests code; it does not need write access. |
| Full-length action commit SHAs | Keep action references immutable; Dependabot is configured to propose reviewed updates. |
| Concurrency cancellation | Avoid spending runner time on superseded commits for the same ref. |
| Ruff + pytest | Catch common static issues and verify runtime behavior. |
| Dependabot for pip and actions | Surface dependency updates in reviewable pull requests. |

The workflow intentionally does not publish packages, deploy services, or access secrets. Those tasks would require a separate threat model and narrowly scoped permissions.


The baseline is Python 3.11 because Python 3.10 reached end of life on October 1, 2026. The matrix includes Python 3.15, the current stable feature series as of this project snapshot. See the [Python release status](https://www.python.org/downloads/) and [Python 3.10 final release announcement](https://blog.python.org/2026/10/python-31022-31117/).
