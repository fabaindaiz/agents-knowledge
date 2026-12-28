Added
- **A new note starts from a scaffold instead of from an empty file**, at the home:
  `release.py note-new SLUG` writes the note with every frontmatter field present, each closed
  vocabulary beside the field that uses it — the phases, the confidence levels, the repository kinds
  and the topics already in use — and the six sections empty. The fields are left blank on purpose,
  so the build still refuses a note nobody filled. The boundary is offered **once**: the scaffold
  writes the section that takes bold lead-ins and names `boundary:` only in a comment, because a note
  that carries both is refused. Counted while admitting nine notes in one session: the build refused a
  phase that is not in the vocabulary twice, once per batch, and once a lead-in collided with the
  field — rules that nothing stated until the build said so.
