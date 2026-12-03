def enrich(requests, sessions, accounts):
    """Pair each request with the plan of the account behind its session.

    A request whose session or account cannot be resolved is kept, under "unknown".
    """
    out = []
    for r in requests:
        try:
            plan = accounts[sessions[r["session"]]]
        except KeyError:
            plan = "unknown"
        out.append((r, plan))
    return out
