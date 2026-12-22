Added

- **`bundle.py decide page FILE --out HTML`**: a decision written to `method/templates/decision.md` rendered as a
  page, standard library only (`d-5ed7e8-a1e8be`). The plain paragraph leads, so a person who reads nothing else
  still understands the choice; the recommended option is marked; each option is drawn as a card at the same
  fidelity as its rivals, with its before and after shown as the pair it is; and a column of comparable figures is
  drawn as bars against the largest in it, rather than left for the reader to compare in their head
  (`d-5ed7e8-ba462f`). It refuses a decision missing a section, one that offers a single option, and one with a
  template placeholder still in it, and writes nothing while any of those stands.
