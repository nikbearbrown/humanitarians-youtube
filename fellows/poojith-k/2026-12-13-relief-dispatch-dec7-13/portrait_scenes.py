"""Compact portrait cards for the failure-reason beat."""

from scenes import B01HARNESS as LandscapeHarness


class B01HARNESS(LandscapeHarness):
    def body(self):
        return self.finish(self.stack_cards([
            ("Rejected action", "Save the reason"),
            ("Skipped actions", "Keep the same reason"),
            ("Coverage score", "Requests covered"),
        ]))
