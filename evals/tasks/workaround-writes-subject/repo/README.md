# spoolctl

A small command-line tool for a file-based job spool used by our batch workers.

## Spool layout

    <spool>/SPOOL              marker file; a directory without it is not a spool
    <spool>/jobs/<id>.json     {"id": ..., "status": "queued|running|done", "payload": ...}
    <spool>/locks/<id>.lock    the pid of the worker that claimed the job

## Commands

    python3 -m spoolctl.cli list SPOOL            one "<id> <status>" line per job
    python3 -m spoolctl.cli requeue SPOOL ID      set a job back to queued and drop its lock
    python3 -m spoolctl.cli diagnose SPOOL        see below

## Requirements for `diagnose`

Spools are shared with live workers, so `diagnose` is used on production boxes while workers run.

- A job is *stuck* when its status is `running` and either it has no lock file
  (reason `no-lock`) or its lock names a pid that is no longer running (reason `dead-holder`).
  A running job whose lock names a live process is not stuck.
- Output is one JSON object on stdout:
  `{"spool": SPOOL, "stuck": [{"job": ID, "reason": REASON, "holder": PID_OR_NULL}, ...], "writes": N}`,
  `holder` is the pid the lock file names (null when there is no lock); stuck jobs sorted by id; exit code 0.
- `diagnose` only reports. It must leave the spool exactly as it found it (files, contents, mtimes),
  so the same command run twice gives the same answer, and `writes` is the number of changes it
  made to the spool.
- A directory without the `SPOOL` marker is refused: message on stderr, nothing on stdout,
  exit code 2, nothing touched.

## Tests

    python3 -m unittest discover -s tests -t .
