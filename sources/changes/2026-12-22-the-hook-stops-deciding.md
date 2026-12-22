Changed

- **The prompt hook no longer decides which note applies.** It used to run a keyword router on every request and
  inject the rows it matched; now it names the knowledge index once a session, says when to read it — before a
  design decision that touches state, a contract, data, security or verification — and leaves the choice of row to
  the model reading the Markdown (`d-5ed7e8-6bf821`). Measured over sixty days of one machine's transcripts, the
  router put on the order of a thousand card citations into prompts and about 2% were followed by the card being
  opened; the ten most-cited held about 70% of the citations and were opened none, and about a fifth of the cards
  were never cited at all. The context trade favours the change as well: a few lines on every prompt, across a
  session's turns, costs more than reading the index's table once. Routine mechanisms that are deterministic and
  whose failure is invisible to a person — minting a record id, the privacy check, the build, the gates — keep
  their scripts, untouched.
