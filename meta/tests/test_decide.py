"""The decision page: a decision that can be shown is shown, and a decision that cannot be compared is refused."""

from __future__ import annotations

from pathlib import Path

from meta.tests.support import Base, bundle

GOOD = """# Decision: which way

State on 2026-01-01 · decided by open · reversible with work

## In one paragraph

The plain words a person reads first, with nothing else needed to follow them.

## The recommendation

**Keep it as it is.** Because the measurement says so, and only a failed prediction would change it.

## What is true today

| What | Today | Measured how |
|---|---|---|
| Empty units | 28 % | counted |
| Long units | 14 % | counted |

## The options

### Keep it as it is

- **Before → after:** a slow thing → the same slow thing, measured.
- **Price:** 0 h.
- **What it forecloses:** nothing.

### Build the other thing

- **Before → after:** a slow thing → a faster thing nobody has measured.
- **Price:** 4 h.
- **What it forecloses:** the simpler path.

## Side by side

| Criterion | Weight | Keep it | Build it |
|---|---|---|---|
| Hours | unweighted | 0 | 4 |
| Reach | high | 24 | 2 |

## What the answer unblocks

- **The next phase:** it starts.

## What was not asked

Anything about a different decision.
"""


class DecidePage(Base):
    def page(self, text: str) -> tuple[str | None, list[str]]:
        path = self.root / "decision.md"
        path.write_text(text, encoding="utf-8")
        template = Path(bundle.__file__).resolve().parent.parent / "method/templates/decide-page.html"
        return bundle.decide_page(path, template)

    def test_a_whole_decision_renders_its_options_its_pairs_and_its_bars(self) -> None:
        page, problems = self.page(GOOD)

        self.assertEqual(problems, [])
        assert page is not None
        self.assertEqual(page.count('class="opt"') + page.count('class="opt pick"'), 2)
        self.assertEqual(page.count('class="opt pick"'), 1, "exactly the recommended option is marked")
        self.assertEqual(page.count('class="ba"'), 2, "each option's before and after is drawn as a pair")
        self.assertGreater(page.count('class="bar"'), 0, "a column of comparable figures is drawn")

    def test_a_figure_is_drawn_against_the_largest_in_its_column(self) -> None:
        page, _ = self.page(GOOD)
        assert page is not None

        self.assertIn('style="width:100.0%"', page, "the largest figure fills its bar")
        self.assertIn('style="width:50.0%"', page, "half the largest fills half of it")

    def test_one_option_is_refused_because_a_decision_compares(self) -> None:
        text = GOOD.replace("""### Build the other thing

- **Before → after:** a slow thing → a faster thing nobody has measured.
- **Price:** 4 h.
- **What it forecloses:** the simpler path.

""", "")

        page, problems = self.page(text)

        self.assertIsNone(page)
        self.assertTrue(any("compares at least two" in p for p in problems), problems)

    def test_a_missing_section_is_named_and_nothing_is_written(self) -> None:
        text = GOOD.replace("## The recommendation\n\n**Keep it as it is.** Because the measurement says so, and only a failed prediction would change it.\n\n", "")

        page, problems = self.page(text)

        self.assertIsNone(page)
        self.assertIn("no `## The recommendation` section", problems)

    def test_a_placeholder_left_in_is_refused(self) -> None:
        text = GOOD.replace("The plain words a person reads first, with nothing else needed to follow them.",
                            "<the plain words a person reads first>")

        page, problems = self.page(text)

        self.assertIsNone(page)
        self.assertTrue(any("placeholder still to fill" in p for p in problems), problems)

    def test_the_tab_name_is_a_few_words_and_survives_a_render(self) -> None:
        self.assertEqual(bundle._page_tab("Decision: should a scheduler start sessions with nobody present?"),
                         "Should a scheduler start")
        self.assertEqual(bundle._page_tab("which way"), "Which way")
        self.assertEqual(bundle._page_tab("Decision: "), "Decision")

    def test_the_page_tab_is_not_the_whole_question(self) -> None:
        page, _ = self.page(GOOD)
        assert page is not None

        self.assertIn("<title>Which way</title>", page)
        self.assertIn("<h1>Decision: which way</h1>", page)


class FiguresDrawnOnlyWhenComparable(Base):
    """A review of 2026-12-22 ran the first version and got three bars on one scale for `90%`, `2 h`, `3`,
    with the longer duration drawn shorter than the shorter one. A drawing that misleads is worse than a
    number the reader compares themselves."""

    def table(self, *cells: str) -> str:
        rows = ["| What | Figure |", "|---|---|"] + [f"| row | {c} |" for c in cells]
        return bundle._decide_table(rows)

    def test_a_column_mixing_units_is_not_drawn(self) -> None:
        self.assertEqual(self.table("90%", "2 h", "3").count('class="bar"'), 0)

    def test_a_column_of_one_unit_is_drawn(self) -> None:
        self.assertEqual(self.table("90%", "45%").count('class="bar"'), 2)

    def test_durations_in_different_units_are_not_drawn_against_each_other(self) -> None:
        self.assertEqual(self.table("5 min", "2 h").count('class="bar"'), 0)

    def test_a_date_column_is_not_a_quantity(self) -> None:
        self.assertEqual(self.table("2024-01-05", "2026-12-22").count('class="bar"'), 0)

    def test_a_column_of_zeroes_draws_nothing_rather_than_empty_bars(self) -> None:
        self.assertEqual(self.table("0", "0").count('class="bar"'), 0)

    def test_a_thousands_separator_is_not_a_decimal_point(self) -> None:
        self.assertEqual(bundle._decide_number("1,000"), 1000.0)
        self.assertEqual(bundle._decide_number("1,5"), 1.5)

    def test_a_single_row_is_not_a_comparison(self) -> None:
        self.assertEqual(self.table("90%").count('class="bar"'), 0)

    def test_a_column_with_a_word_in_it_is_left_as_text(self) -> None:
        self.assertEqual(self.table("24", "high").count('class="bar"'), 0)

    def test_a_plan_page_tab_is_a_few_words_too(self) -> None:
        """The plan page had the same long tab the decision page did; a hand fix there would have been lost by
        the next render in exactly the same way."""
        self.assertEqual(bundle._page_tab("Plan: the run that advances alone, and the decision it hands back"),
                         "The run that advances")
