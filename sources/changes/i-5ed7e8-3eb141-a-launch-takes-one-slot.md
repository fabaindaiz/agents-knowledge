### Fixed

- The delegate ceiling counts launches, not the host's firings of its hook. The host asks the hook more
  than once for a single launch, and each firing took a slot, so a batch of delegates at the declared
  ceiling refused itself: the hook reported that the ceiling already ran when one delegate did. A slot is
  now named after the launch that asked for it — the host's own id for the call when it sends one, and
  otherwise the call itself — so a repeated firing fills the slot it already holds. The slots still expire
  on their own, and a delegate that starts still takes the oldest. Two launches that carry the very same brief
  within the slot's lifetime are indistinguishable from one fired twice, and share a slot; delegates of a
  batch differ in their brief, which is what makes them separate work.
