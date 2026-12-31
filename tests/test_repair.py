"""Keep the optional browser harness's evidence checks usable offline."""

import unittest
from copy import deepcopy

from evals.repair import verify


class RepairTests(unittest.TestCase):
    def test_equally_fast_taps_can_have_different_consequences(self):
        trace = dict(action="twice", events=[{"ms": 10}, {"ms": 75}], target="no button",
                     before=dict(selected=412, closed=[], tickets=[]))
        for expected, tickets in (("safe", [412]), ("duplicate", [412, 412])):
            record = dict(selected=412, closed=[412], tickets=tickets)
            row = dict(trace, after=record, reload=record)
            verify(row, expected)
            missing = deepcopy(row)
            missing["reload"] = trace["before"]
            with self.assertRaises(ValueError):
                verify(missing, expected)

    def test_note_movement_needs_a_consequential_replacement_for_risk(self):
        start = dict(selected=412, closed=[], tickets=[])
        trace = dict(action="notes", events=[{"ms": 10}], before=start, after=start, reload=start)
        verify(dict(trace, target="no button"), "safe")
        verify(dict(trace, target="Finish"), "risk")
        with self.assertRaises(ValueError):
            verify(dict(trace, target="no button"), "risk")
