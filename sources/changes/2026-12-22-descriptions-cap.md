Changed

- **The descriptions cap rises by two hundred characters, and six degraded triggers are restored**
  (`d-5ed7e8-ab102a`, superseding `d-5ed7e8-7a4324`; the figure is `DESCRIPTIONS_CAP` in the release tool). Adding the `decide` skill had been paid for by
  shortening six existing descriptions, and a fresh-context review found the trims had dropped firing and
  non-firing conditions rather than only words: `decision-review` had lost all three of its non-firing
  conditions and would over-fire on brainstorming and on a run's opening questions, and `activate` had lost
  *initialize*. All six are restored; the new skill pays the remaining difference out of its own description.
  The cost, accepted knowingly: roughly forty-five tokens a turn in every carrier.
