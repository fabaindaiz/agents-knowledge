Changed
- **The guard asks where it used to refuse, and checks where it used to skip** (`d-5ed7e8-a7767c`,
  narrowing `d-5ed7e8-5cedf9`). Measured first, over the guard's own log and the home's transcripts: the
  refusals that reached the owner were not the dangerous acts the rules were written for but ordinary work —
  a discard of content git still held, a removal of a scratch folder the agent had just made, a heredoc
  writing a test fixture that held a secret's name. Four narrowings, each with the rule it stands for intact:
  - **Discarding uncommitted work** is refused only while some affected content is in no object git holds,
    and asked otherwise. Content git holds is content `git cat-file` or `git fsck --lost-found` brings back,
    so it was never the loss the rule names. A path git cannot be asked about counts as lost.
  - **A recursive removal outside the repository** passes inside the host's scratch folders for this
    repository's sessions — in *either* shape the host has used for them, which is the actual defect: the
    rule knew one shape and refused the agent's own workspace under the other. Elsewhere it is refused over
    the root, the home folder itself, anything holding the repository and the system's own folders, and
    asked everywhere else.
  - **A heredoc given to an interpreter** is refused where a secret's name is used as a path, not where it is
    merely held as text. The old rule read any mention, so writing a test for the rule tripped the rule.
  - **The shell lint stops reading `SHELL`.** It names the login shell, which on a machine whose login shell
    is not the one the host runs commands under is a different shell entirely; the lint skipped more than half
    of every call on such a machine. Only the host's own statement, or `--shell`, opts a command out now.
