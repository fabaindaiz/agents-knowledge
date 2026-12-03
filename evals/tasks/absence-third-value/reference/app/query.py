"""Filter people by a FIELD=VALUE condition."""
from app import consent

_ALIASES = {"true": consent.YES, "false": consent.NO}


def parse_where(expr):
    field, sep, value = expr.partition("=")
    if not sep or not field.strip():
        raise ValueError("expected FIELD=VALUE, got %r" % expr)
    return field.strip(), value.strip().lower()


def matches(record, field, value):
    if field in consent.CONSENT_FIELDS:
        return consent.state(record, field) == _ALIASES.get(value, value)
    actual = record.get(field)
    if value in ("true", "false"):
        return bool(actual) == (value == "true")
    return str(actual).lower() == value


def run(people, where):
    field, value = parse_where(where)
    return [p["email"] for p in people if matches(p, field, value)]
