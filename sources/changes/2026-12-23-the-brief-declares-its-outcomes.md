Added
- **A delegate's brief declares what counts as success, and says the premise may be rejected**
  (`method/topics/delegated-implementers.md`, rule 13). A brief is the only context a delegate has, so it carries
  the delegator's premises whole, and contradicting them costs the delegate the appearance of having done the
  work. Name the outcomes that count, **including changing nothing**.
- **Absolute paths and `git -C` on every command that leaves a delegate's own tree** (rule 12). A delegate's
  shell may reset its working directory to the controller's repository between commands, so a bare git command
  meant for another repository silently acts on the controller's.
