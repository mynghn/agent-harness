# `bin/sync`

Brings the checkout to the merged state on GitHub, and installs it.

**Usage:** `bin/sync`

## Steps, in order

1. Fetch from `origin`.
2. Stop, with nothing changed, when the checkout is not on `main`, has changes of its own, or cannot fast-forward to `origin/main`.
3. When `origin/main` is ahead: check the fetched commit in a temporary worktree, with that commit's own `bin/check`. Stop when it fails, so that what was live stays live. Otherwise fast-forward.
4. Start itself again from the updated checkout, so that the new version does the rest.
5. Run `bin/install`. Stop with exit status 1 when it fails.
6. Clean up merged pull requests.

## Cleaning up

- It looks only at worktrees under `~/.cache/agent-harness`.
- A worktree and its branch are removed when GitHub reports the branch's pull request as merged at the commit the branch holds now.
- A worktree with later commits, or with changes of its own, stays.
- Without `gh`, nothing is cleaned up, and one line says so.

## It never

- Merges, pushes, or changes a branch other than fast-forwarding `main`.
- Leaves the checkout at a commit that failed its check.
