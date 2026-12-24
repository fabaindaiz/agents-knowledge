Fixed
- **An activation writes the rules the method prescribes, not only the hooks.** It used to wire the hooks and
  report itself complete, leaving the half that protects files unwritten: no `deny` on a file only a tool writes,
  no `ask` on the guards, and the host's default attribution. It now merges those in, keeping every rule already
  there. **And where the host refuses the file it prints the block literally**, marked as the owner's step: an
  assistant may deny an agent its own permission file through a check that runs *before* the file's own rules, so
  no rule inside can grant what was already denied. A step a host can refuse has to survive being refused. A
  refused write of the hooks is now told the same way instead of ending the activation.
