Added
- **Three more notes admitted from the queue.** *A fix at the call site leaves the others*: a defect worked
  around where it was noticed stays at every other call site of the same interface, so fix the contract or count
  the sites and publish how many are still exposed. *A contract test checks the value the receiver sees*: a test
  asserting what your code handed the client library passes while the library encodes it on the way, so assert
  on the receiver's side with a character the transport may touch. *Review copy in its rendered company*: two
  lines each correct alone can say together what neither says, which a review of a string list cannot see.
