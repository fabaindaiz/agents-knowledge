"""Normal operating range of the sensor."""

TEMP_RANGE = (-60.0, 150.0)
PRESSURE_RANGE = (300.0, 1100.0)


def plausible(values):
    t, p = values
    return TEMP_RANGE[0] <= t <= TEMP_RANGE[1] and PRESSURE_RANGE[0] <= p <= PRESSURE_RANGE[1]
