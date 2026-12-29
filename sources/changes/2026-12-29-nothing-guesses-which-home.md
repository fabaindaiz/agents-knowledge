Fixed
- **Nothing guesses which home a thing belongs to.** A machine may hold more than one home once a line is
  forked, and homes do not know each other: no repository says which one a carrier means. Four places
  decided it anyway, and all four decided it by position or by being handed a path.
  - The lookup that finds "the home on this machine" returned the **first** directory in the manifest with
    the release tools. It now reports every home it finds, and names none when there are several: a caller
    that must choose asks the person, which is the model's own rule applied to the tool.
  - `splice` wrote a release into any repository handed to it. It now refuses a repository that is **itself
    a home** of some line, and one that takes its releases from **another** home. Either way the release it
    would replace was never adopted from here.
  - `gather` read another line's home as an ordinary carrier and reported its own release work as having
    forked this release. It is now read as a home: not behind, simply not of this line.
  - `register` wrote a row for whatever path it was given. A repository of another line now gets no row, and
    the run says so rather than passing over it in silence.
- Found by forking a line into a second home on the same machine, which is the first time two have existed.
