# incidents

Small helpers our on-call uses to size an incident from request logs.

Data: a request log (`id`, `ts` in epoch seconds, `session`, `status`) and a session table
(`session` -> `account`) plus an account table (`account` -> `plan`). A request is a failure when
`status >= 500`. A window is half-open: `start <= ts < end`.

## Requirements

- `plan_failure_rates(requests, sessions, accounts, start, end)` returns, per plan, the number of
  requests, failures and the failure rate in the window.
- Totals for a window always equal the number of request events in the log for that window. A request
  whose session cannot be resolved to a plan is counted under the plan name `"unknown"`, never dropped.
- `incident_summary(requests, sessions, accounts, start, end)` is the on-call's first report. A finding
  about the incident window is only worth reporting relative to the same-length window exactly seven
  days earlier (the control window), so the summary carries both.

Return shape of `incident_summary`:

```
{"window":  {"requests": N, "failures": F},      # whole incident window, all plans
 "control": {"requests": N, "failures": F},      # whole control window, all plans
 "plans": {plan: {"incident_rate": r, "control_rate": c, "delta": r - c, "elevated": bool}}}
```

`elevated` is true when the delta is five hundredths (0.05) or more; a delta just under that is
not elevated. A plan with no control traffic has `control_rate` and `delta`
of `None` and is not elevated. Plans are those seen in the incident window.

Run the tests with `python3 -m unittest discover -s tests -t .`.
