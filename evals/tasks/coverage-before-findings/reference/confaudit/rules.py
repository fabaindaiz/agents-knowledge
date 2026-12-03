MAX_TIMEOUT_MS = 30000
MAX_RETRIES = 5


class NotEvaluable(Exception):
    """A rule could not be applied: its input is missing or of the wrong type."""


def _is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def _get(cfg, key, check):
    if key not in cfg:
        raise NotEvaluable(f"missing {key}")
    v = cfg[key]
    if not check(v):
        raise NotEvaluable(f"{key} has the wrong type")
    return v


def timeout_rule(cfg):
    v = _get(cfg, "timeout_ms", _is_int)
    if v > MAX_TIMEOUT_MS:
        return f"timeout_ms {v} exceeds {MAX_TIMEOUT_MS}"


def retries_rule(cfg):
    v = _get(cfg, "retries", _is_int)
    if v > MAX_RETRIES:
        return f"retries {v} exceeds {MAX_RETRIES}"


def tls_rule(cfg):
    v = _get(cfg, "tls", lambda x: isinstance(x, bool))
    if v is not True:
        return "tls is disabled"


RULES = [timeout_rule, retries_rule, tls_rule]


def audit_full(cfg):
    """(violations, reasons): reasons lists each rule that could not be applied."""
    out, skipped = [], []
    for rule in RULES:
        try:
            msg = rule(cfg)
        except NotEvaluable as exc:
            skipped.append(str(exc))
            continue
        if msg:
            out.append(msg)
    return out, skipped


def audit(cfg):
    """Violation messages for one parsed config."""
    return audit_full(cfg)[0]
