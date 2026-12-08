"""The router reaches each guide's topic document from a plain request (`d-5ed7e8-427559`).

A topic loaded at the moment of use is reached two ways: the skill that names it, and `bundle.py lookup`
for a task with no skill. The second depends only on the words of the `Load it when` sentence, so a topic
whose sentence says "colour" is unreachable from a request that says "colors". One plain request per topic,
in the words a person would type, read against the release as built.
"""
from __future__ import annotations

import unittest

from meta.tests.support import ROOT, bundle

B = bundle

REQUESTS = {
    "visual-design": "change the colors of this screen",
    "ui-copy": "write the empty state text for this list",
    "accessibility": "add an accessibility label to this button",
    "talk-slides": "make the slides for a talk",
    "debug-instrumentation": "add a debug overlay to see what the device does",
    "delegated-implementers": "brief a delegate to implement this task",
}


class TopicReach(unittest.TestCase):
    def test_each_guide_topic_is_reached_by_a_plain_request(self) -> None:
        tree = ROOT / ".agents"
        for topic, request in REQUESTS.items():
            with self.subTest(topic=topic):
                slugs = [hit.slug for hit in B.lookup(tree, request)]
                self.assertIn(topic, slugs, f"{request!r} reached {slugs}")


if __name__ == "__main__":
    unittest.main()
