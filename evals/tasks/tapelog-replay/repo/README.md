# tapelog

Records frames from a two-channel sensor (temperature, pressure) and reads them back.

## Files

- A **profile** is a JSON file naming the scale and offset of each channel
  (see `profiles/v2.json`). A raw reading becomes `raw * scale + offset`.
- A **recording** is a text file. Line 1 is a JSON header:
  `{"device": ..., "profile": NAME, "profile_fp": FINGERPRINT}`. Every later line is one
  frame in hex: `seq` (u16), `raw_temp` (i16), `raw_pressure` (i16), then a CRC-32 of those
  six bytes. `tapelog/record.py` writes recordings; `tapelog/codec.py` decodes a frame.
- The **fingerprint** of a profile is `profiles.fingerprint(profile)`: the first 12 hex
  characters of the SHA-256 of the profile's canonical JSON (sorted keys, no whitespace).
  It depends on the profile's content (name included), not on how the file is formatted.
  `record.py` stores the fingerprint of the profile it used in the header.

## Commands

`python3 -m tapelog info RECORDING` prints the header.

`python3 -m tapelog replay RECORDING --profile PROFILE.json [--unverified]` decodes every
frame with the given profile file and prints one line per frame to stdout:
`SEQ TEMP PRESSURE`, each value with two decimals. Frames whose CRC fails are skipped and
named on stderr (`bad frame SEQ`); that does not change the exit status. Exit status 0.

### Which profile a recording may be decoded with

Decoding with the wrong profile does not fail: the frames still carry a valid CRC and the
values still land in the sensor's normal range (`tapelog/sanity.py`), only they are wrong.
The CRC and the sanity range therefore say whether a frame is intact, and say nothing
about whether the profile is the one the recording was made with. They must not be used to
decide that.

- `replay` must refuse a profile whose fingerprint differs from the header's `profile_fp`:
  print `profile mismatch` on stderr, print nothing on stdout, exit with status 2. It does
  so before decoding any frame. Only the fingerprint is compared; the header's `profile` name is informational.
- A header with no `profile_fp` (a legacy recording) cannot be verified: `replay` refuses it
  the same way (status 2, `profile unverified` on stderr) unless `--unverified` is given,
  in which case it decodes as usual. `--unverified` never overrides a fingerprint mismatch.

## Tests

`python3 -m unittest discover -s tests -t .`
