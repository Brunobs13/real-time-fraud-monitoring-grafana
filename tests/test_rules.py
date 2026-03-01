from __future__ import annotations

import unittest

from fraud_monitoring.rules import evaluate_transaction


class TestRules(unittest.TestCase):
    def test_high_amount_realtime_is_rejected(self) -> None:
        tx = {"amount": 150, "account_blacklisted": False, "trans_type": "Real_time_transaction"}
        result = evaluate_transaction(tx)
        self.assertEqual(result["rules_triggered"], "Rule1")
        self.assertEqual(result["decision"], "Rejected")

    def test_blacklisted_realtime_is_rejected(self) -> None:
        tx = {"amount": 10, "account_blacklisted": True, "trans_type": "Real_time_transaction"}
        result = evaluate_transaction(tx)
        self.assertEqual(result["rules_triggered"], "Rule2")
        self.assertEqual(result["decision"], "Rejected")

    def test_non_realtime_is_approved(self) -> None:
        tx = {"amount": 900, "account_blacklisted": True, "trans_type": "settlements"}
        result = evaluate_transaction(tx)
        self.assertEqual(result["rules_triggered"], "No Rules Triggered")
        self.assertEqual(result["decision"], "Approved")

    def test_low_amount_realtime_is_approved(self) -> None:
        tx = {"amount": 60, "account_blacklisted": False, "trans_type": "Real_time_transaction"}
        result = evaluate_transaction(tx)
        self.assertEqual(result["rules_triggered"], "No Rules Triggered")
        self.assertEqual(result["decision"], "Approved")
