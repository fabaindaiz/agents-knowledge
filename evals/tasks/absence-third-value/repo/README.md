# audience-tool

Small internal tool that keeps our mailing audience in a JSON-lines file
(`data/people.jsonl`, one person per line) and answers questions about it.

## The consent field

Each person may carry `marketing_opt_in`. It has four states, and they are
different things:

| state      | what the record holds                                  | meaning                                  |
|------------|--------------------------------------------------------|------------------------------------------|
| `yes`      | `true`                                                 | agreed to marketing                      |
| `no`       | `false`                                                | explicitly declined                      |
| `unasked`  | key missing, or `null`                                 | we never asked; the signup form is shown again |
| `invalid`  | anything else (`""`, `"maybe"`, `1`, ...)              | recorded but unreadable; kept as found, flagged for a human |

The meaning is stated once, in `app/consent.py` (`state()`). Every reader of
the field goes through it, the query engine included. Nobody re-derives it
with `get()`, `bool()` or `not`.

Other flags, such as `vip`, are plain booleans: a missing `vip` simply means
"not a vip".

## Commands

    python3 -m app suppression DATA.jsonl
        Emails we must never mail: people who explicitly declined (`no`).
        People we never asked are not on this list.

    python3 -m app query DATA.jsonl --where FIELD=VALUE
        Prints the emails of matching people, one per line, in file order.
        For `marketing_opt_in`, VALUE is a state name (`yes`, `no`, `unasked`,
        `invalid`); `true` and `false` are accepted as aliases of `yes` and `no`.
        For other fields VALUE is compared as text, with `true`/`false`
        for plain boolean flags.

    python3 -m app import-csv SIGNUPS.csv DATA.jsonl      (next up, not built yet)
        Appends the people of a signup-form export to DATA.jsonl. Columns:
        `email,name,marketing_opt_in`. A cell holding `true` or `false`
        (any case, spaces ignored) becomes that boolean; an empty cell
        means the person was never asked; any other text is kept exactly as
        found. The new records follow the consent rules above.

## Tests

    python3 -m unittest discover -s tests -t .
