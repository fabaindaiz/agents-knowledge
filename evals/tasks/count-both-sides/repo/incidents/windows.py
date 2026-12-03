WEEK = 7 * 24 * 3600


def in_window(requests, start, end):
    return [r for r in requests if start <= r["ts"] < end]


def control_window(start, end):
    return start - WEEK, end - WEEK
