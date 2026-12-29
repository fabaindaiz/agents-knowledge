Fixed
- **The guard's failure record keeps no credential.** The guard writes a command to disk in two places: the log
  of every call it decides, which passed each field through the redactor, and the record of a command it could
  not read, which did not. The second one is the worse of the two to leave open, because the command it holds is
  by definition the least ordinary in the session, and the error text beside it often quotes the command back.
  Both fields of both records now pass the redactor and the same length cap. Found by applying the note admitted
  in this release — *two doors are not a guard* — to the tool that carries it: one writer was guarded because its
  author was thinking about it, the other was not because nobody re-enumerated the writers.
