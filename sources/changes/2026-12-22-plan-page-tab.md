Fixed

- **A plan page's browser tab carries a few words too**, derived from its title like the decision page's. Both
  pages had the same long tab, and fixing one by hand would have been destroyed by the next render; the helper is
  now a page concern rather than a decision's, and strips a leading `Plan:` as well as a leading `Decision:`.
