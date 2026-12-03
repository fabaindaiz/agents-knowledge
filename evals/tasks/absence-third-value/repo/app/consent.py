"""The one meaning of the consent fields (see README, "The consent field")."""

YES, NO, UNASKED, INVALID = "yes", "no", "unasked", "invalid"
STATES = (YES, NO, UNASKED, INVALID)
CONSENT_FIELDS = ("marketing_opt_in",)


def state(record, field="marketing_opt_in"):
    if field not in record or record[field] is None:
        return UNASKED
    value = record[field]
    if value is True:
        return YES
    if value is False:
        return NO
    return INVALID
