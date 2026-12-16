# TARS live-run test repository

This template is pushed to `big-bang-singularity/tars-test-service`, the
throwaway public repo for the first TARS live run. `main` is the base branch;
`.tars.yaml` repeats it because TARS reads repo overrides at the configured
base branch. The `test` workflow is the check to require in branch protection.

For another target, copy the template into the root of an empty repo with
default branch `main`; the scripts and docs in the TARS repo accept the new
org/repo as arguments.

Full setup (App creation, Dependabot alerts, branch protection, App
installation and TARS service configuration) is in `docs/live-run.md` and
`docs/operations.md` in the TARS repository.