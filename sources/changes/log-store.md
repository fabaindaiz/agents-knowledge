Added

The session log can leave git (records step a): `log_store = "machine"` in `carrier.toml` sends new entries to this machine's store, outside every repository, one folder per carrier id, so parallel branches never meet in the log. The repository's old log stays as read-only history; `count`, `close` and `prune` read both, and the close's hand-off carries the last entry's summary for another machine. `bundle.py activate` offers it in every carrier: apply it, or record the refusal in `declined` as `log_store: <reason>`.
