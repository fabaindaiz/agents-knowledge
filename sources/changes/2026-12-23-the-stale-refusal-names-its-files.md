Fixed
- `release.py commit`, refusing because the release in what would be committed is stale, now **names the files to
  add**. It already held them — every problem it lists begins with the path that is wrong — and saying only *name
  its files too* sent the caller searching for an answer the refusal was holding. Counted three times in one
  session.
