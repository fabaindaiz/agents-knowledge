Added
- **Three more notes from the queue, waiting since 0.0.33.** *A retry loop needs a ceiling and a dead letter*:
  the classification of what is worth retrying and the ceiling that ends the attempts are two policies, and a
  permanent rejection relayed as a generic server error turns a terminal failure into a retriable one for
  everyone downstream. *A parsed value is never the truncated one*: a reduction made to fit a screen is for a
  person, and code reading it decides from the screen rather than from the system. *A relayed closed vocabulary
  turns an unknown value into a refusal*: a field another service owns is on that service's release schedule,
  and where the consumer reads "could not verify" as permission to proceed, the refusal fails open.
