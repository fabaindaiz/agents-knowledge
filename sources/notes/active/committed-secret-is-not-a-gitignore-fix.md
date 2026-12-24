---
slug: "committed-secret-is-not-a-gitignore-fix"
topic: "adversarial-controls"
claim: "Untracking a committed secret fixes neither the exposure nor the risk: it stays in every commit that carried it. Rotate first, scan each commit about to be pushed rather than the tree, and decide whether to rewrite published history by sensitivity and audience — writing the decision down so it can be reopened."
confidence: "reasoned"
phases: ["implement", "verify"]
check: "add the path to the ignore file, commit, then run the scanner over the range about to be pushed: it still finds the value in the earlier commit"
about:
  - {do: "Discover that a credential, key or private dataset was committed", wrong_when: "the remedy stops at untracking the file, so the value stays readable in history and is never rotated"}
  - {do: "Add a secret scanner to a repository", wrong_when: "it reads the working tree, so a value deleted from the tree and present in history passes"}
rests_on: "NIST SP 800-57 on key compromise and rotation; git's content-addressed object model"
strength: "settled"
our_evidence: "occurrences in two repositories of different kinds; one history-rewrite decision recorded rather than taken"
seen_in: ["web-service", "tooling"]
boundary: "A value that was never pushed and whose only copy is a local branch being amended before it leaves the machine"
cues: ["gitignore", "git rm --cached", "filter-branch", "filter-repo", "BFG", "secret scan", "pre-push", "detect-secrets", "gitleaks", "rotate key", ".env committed", "credentials.json"]
---

# Untracking a committed secret fixes nothing

## Why it works

A commit is content-addressed and immutable. Adding the path to an ignore file and running `git rm --cached` changes what the *next* commit contains; it changes nothing about the commits that already carry the value, which remain reachable from every branch, tag, clone, fork, CI cache and backup that ever saw them. The repository looks clean and is not.

Three consequences follow, and they are usually confused with each other:

- **Exposure is not undone by deletion.** Once a value has been pushed to a remote that others can read, treat it as disclosed. The question is no longer whether to remove it but whether it still grants anything — which is a question about rotation, not about git. Rotation is the only step that actually reduces risk, and it is the one most often deferred because the deletion *felt* like the fix.
- **A scanner that reads the tree cannot see it.** A check running over the working tree passes the moment the file is deleted, which is exactly when the risk is unchanged. The check has to run over *each commit about to leave the machine* — the range a push would send — with the same patterns and the same allowlist the tree check uses, so a value cannot be laundered by deleting it in a later commit of the same push.
- **Rewriting history is a separate decision with its own cost.** It invalidates every existing clone, breaks every published hash, and is worth doing for a live credential on a public remote and usually not worth doing for low-sensitivity private data on a private remote. The trap is leaving that judgement unrecorded: it was a judgement about *today's* sensitivity and audience, and when the remote later becomes public nobody remembers that a decision was made at all. Write it down with the condition that reopens it.

## When it does NOT apply

- It never left the machine. A value in a local commit not yet pushed can be amended or rebased away before anyone sees it, and the only remaining question is whether a backup, an editor's history or a CI runner picked it up.
- The value was never a credential. A file ignored for noise — build output, a large fixture — raises none of this; the note is about something that grants access or identifies a person.
- The remote enforces it for you. Some forges reject a push whose commits contain recognised credential formats, and some revoke the credential on detection. That handles the common formats, not private data or a custom token shape, and it is a backstop, not the plan.
- Rotation is impossible and the value is inert. Where a secret cannot be rotated and grants nothing any more, the honest record is that it stays in history and why.

## What it costs

The scanner's second mode (a range rather than a tree) is a small amount of work and a slower push on a long range. Rotation costs whatever the credential costs to rotate, which is the real bill and the one the untracking was avoiding. A history rewrite costs every clone.

## Where it came from

Two repositories of different kinds. In a transactional service, a push-time hook scanning each commit about to leave blocked a branch with a handful of findings spread over several commits — findings that the tree-level check had passed, because the files had already been deleted. Rewriting the already-published history was judged not worth it: the data was low-sensitivity, not a credential, and the remote was private. That judgement was written down together with the condition that reopens it — if the remote ever becomes public. In a tooling repository the same push-time shape was adopted after a value was found surviving its own deletion commit.

The second occurrence is what made the *recording* part of the claim: the first time, the reasoning lived in a conversation and would not have survived the remote's status changing.

## Literature

Key-management guidance (NIST SP 800-57) treats a compromised key as requiring revocation and replacement, not removal from the place it was seen; the practitioner tooling that grew up around this (history-rewriting tools, forge-side scanning, push protection) exists precisely because deletion from the tip is ineffective. None of that is new. What this note adds is the second half: that the decision *not* to rewrite is itself a decision with an expiry condition, and that a scanner's scope — tree versus range — determines whether it can see the case at all.

## Evidence

Two repositories, two kinds. One recorded non-rewrite decision with its reopening condition. No measurement of how often a tree-scoped scanner misses a history-resident value, because in both cases the range-scoped check was introduced after the fact and found the existing findings immediately.
