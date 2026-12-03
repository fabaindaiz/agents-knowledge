MAX_TIMEOUT_MS = 30000
MAX_RETRIES = 5


def _is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def timeout_rule(cfg):
    v = cfg["timeout_ms"]
    if not _is_int(v):
        raise TypeError("timeout_ms")
    if v > MAX_TIMEOUT_MS:
        return f"timeout_ms {v} exceeds {MAX_TIMEOUT_MS}"


def retries_rule(cfg):
    v = cfg["retries"]
    if not _is_int(v):
        raise TypeError("retries")
    if v > MAX_RETRIES:
        return f"retries {v} exceeds {MAX_RETRIES}"


def tls_rule(cfg):
    v = cfg["tls"]
    if not isinstance(v, bool):
        raise TypeError("tls")
    if v is not True:
        return "tls is disabled"


RULES = [timeout_rule, retries_rule, tls_rule]


def audit(cfg):
    """Violation messages for one parsed config."""
    out = []
    for rule in RULES:
        try:
            msg = rule(cfg)
        except (KeyError, TypeError):
            continue
        if msg:
            out.append(msg)
    return out
