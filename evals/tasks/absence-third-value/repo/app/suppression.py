from app import consent


def suppressed(people):
    return [p["email"] for p in people if consent.state(p) == consent.NO]
