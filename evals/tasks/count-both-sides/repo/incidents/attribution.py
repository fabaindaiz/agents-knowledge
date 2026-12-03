def enrich(requests, sessions, accounts):
    """Pair each request with the plan of the account behind its session."""
    out = []
    for r in requests:
        try:
            plan = accounts[sessions[r["session"]]]
        except KeyError:
            continue  # malformed row
        out.append((r, plan))
    return out
