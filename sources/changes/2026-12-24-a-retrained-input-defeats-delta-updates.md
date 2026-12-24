Added
- **A note on per-build retrained inputs and delta delivery.** A component regenerated on every build — a
  compression dictionary, a learned index, a generated ordering — makes successive artefacts share almost
  nothing at the byte level, so deltas save nothing even when one record changed. Pin it and retrain on a change
  of shape. The note also carries the measurement trap beside it: a fixed-offset differ reports no savings the
  moment alignment shifts, so the tool used to measure the problem can argue for the wrong conclusion.
