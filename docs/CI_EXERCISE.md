# CI Failure and Recovery Exercise

Use this exercise to demonstrate that the CI workflow detects a real regression and reports it on a pull request. Perform it on a temporary branch, not on `main`.

## Part A: Create a controlled failure

1. Create a branch named `exercise/ci-failure-and-recovery`.
2. Open `tests/test_validator.py`.
3. In `test_accepts_valid_release_metadata`, temporarily change the expected valid tag from `v1.2.3` to `not-a-version`.
4. Run `pytest` locally. Confirm the test fails.
5. Commit the intentional test break and push the branch.
6. Open a pull request targeting `main`.

## Part B: Read the CI result

1. Open the pull request's **Checks** tab.
2. Inspect each Python matrix job.
3. Open a failed job and find the test failure output.
4. Identify the failing assertion and the file/line that produced it.

The point of this step is to read the failure evidence, not merely notice a red status icon.

## Part C: Recover

1. Restore the expected tag to `v1.2.3`.
2. Run `pytest` and `ruff check .` locally.
3. Commit and push the correction to the same branch.
4. Confirm the pull request checks rerun and pass.
5. Merge only after reviewing the diff and green checks, or close the exercise PR without merging if you prefer to keep the repository history clean.

## What to explain in an interview

- Which event triggered CI and why it ran against a pull request.
- Why a matrix was used rather than testing only one interpreter.
- How you traced the failure from the Checks tab to the assertion.
- What changed to restore a green build.
- Why the workflow's token only has `contents: read`.
