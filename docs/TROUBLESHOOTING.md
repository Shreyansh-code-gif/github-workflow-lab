# CI Troubleshooting

## CI cannot install the package

- Confirm `pyproject.toml` is at the repository root.
- Confirm the package exists under `src/release_validator/`.
- Run `python -m pip install -e '.[dev]'` locally and inspect the first installation error.

## Tests fail during import

- Check that the CI installation step completed successfully.
- Run `pytest -q` from the repository root.
- Confirm imports use `release_validator`, not a local folder name or an outdated module path.

## Ruff reports an error

- Run `ruff check .` locally to reproduce the exact diagnostic.
- Fix the source issue where possible rather than disabling the rule globally.
- Use `ruff check . --fix` only after reviewing the proposed edits.

## One Python matrix job fails

- Compare the failing Python version with `requires-python` in `pyproject.toml`.
- Check whether the code or a development dependency uses a feature unavailable in that version.
- Reproduce with the matching Python interpreter before changing the version matrix.

## CI was not triggered

- Confirm the branch and event match the workflow triggers in `.github/workflows/ci.yml`.
- Check the Actions tab for repository-level workflow restrictions or a disabled workflow.
- For a manual run, use the workflow's `workflow_dispatch` event.

## Permission errors

CI currently requests only `contents: read`. Do not add broader token permissions to hide an unrelated problem. Add a permission only when a documented workflow step genuinely needs it.
