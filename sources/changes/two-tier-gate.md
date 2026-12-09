Changed

The gate runs in two tiers (`d-5ed7e8-1e9727`, from `p-da0fe5a469` and `p-7e2137df82`): per task, the task's own tests and the fast checks, chained to the commit or run by the pre-commit hook, never both; the full gate only at an integration point (the end of a milestone or batch, a merge, the cut, a push of the default branch, a close), by pre-push and pre-merge-commit or chained before them (`prompt-context.md` §21.3, `guide.md` step 7, the `brief` skill). A commit, push or merge is reported done only after its hash or ref is read back (`p-7421594805`).
