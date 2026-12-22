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
        self.assertEqual(bundle._decide_tab("Decision: should a scheduler start sessions with nobody present?"),
                         "Should a scheduler start")
        self.assertEqual(bundle._decide_tab("which way"), "Which way")
        self.assertEqual(bundle._decide_tab("Decision: "), "Decision")

    def test_the_page_tab_is_not_the_whole_question(self) -> None:
        page, _ = self.page(GOOD)
        assert page is not None

        self.assertIn("<title>Which way</title>", page)
        self.assertIn("<h1>Decision: which way</h1>", page)
