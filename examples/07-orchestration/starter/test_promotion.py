import unittest
from unittest.mock import patch
from promotion import can_promote

class PromotionTests(unittest.TestCase):
    def test_known_failed_gate(self):
        self.assertFalse(can_promote("typing-live", "demo-r1"))

    def test_unknown_revision(self):
        self.assertFalse(can_promote("typing-live", "unknown"))

    def test_known_pass_gate(self):
        with patch("promotion.quality_status", return_value={"gate": "PASS"}) as authority:
            self.assertTrue(can_promote("typing-live", "demo-pass"))
            authority.assert_called_once_with("typing-live", "demo-pass")
