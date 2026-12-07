# Repository Workflow Guide

This repository uses a small, reviewable workflow rather than committing directly to `main`.

## 1. Create a focused branch

Use one branch per change. Examples:

- `feat/add-release-validation`
- `fix/handle-invalid-json`
- `docs/clarify-local-setup`

Keep each pull request narrow enough to review independently.

## 2. Make the change testable

For behavior changes, update or add a test that describes the expected behavior. Run the checks locally:

```bash
pytest
ruff check .
```

## 3. Open a pull request

Open a PR against `main`. Complete the PR template with the problem, implementation, verification evidence, and any risks.

## 4. Review CI results

The `CI` workflow runs on pushes to `main`, pull requests targeting `main`, and manual dispatch. It checks Python 3.11, 3.13, and 3.15. Each matrix job installs the project, runs Ruff, and executes pytest.

A green CI run is necessary, but it does not replace human review. Review the diff, test coverage, permissions, and documentation before merging.

## 5. Merge deliberately

Resolve requested changes, confirm required checks are green, and use the repository's selected merge method. Delete the feature branch after merging when it is no longer needed.

## Why the workflow is configured this way

- `permissions: contents: read` keeps the CI token read-only.
- Actions are pinned to full commit SHAs; Dependabot checks for action updates weekly.
- `concurrency` cancels superseded runs for the same workflow/ref.
- A Python matrix checks compatibility across supported versions.
- Dependabot checks pip and GitHub Actions dependencies weekly.
- The workflow does not publish releases or use secrets; no write permission is needed.

## Optional: protect the `main` branch

After the first CI run has created the status checks, open **Settings → Rules → Rulesets** and create a branch ruleset targeting `main`. Consider enabling:

- Require a pull request before merging.
- Require the `Python 3.11`, `Python 3.13`, and `Python 3.15` status checks.
- Block force pushes and branch deletion.

For a solo portfolio repository, keep a recovery path for accidental lockouts and verify the ruleset with a test pull request before relying on it. Do not require status checks until they have appeared in the repository's Actions history.
