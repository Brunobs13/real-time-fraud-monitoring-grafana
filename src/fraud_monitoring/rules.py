from __future__ import annotations

from typing import Any


RULE_REALTIME_HIGH_AMOUNT = "Rule1"
RULE_BLACKLISTED_ACCOUNT = "Rule2"
RULE_NONE = "No Rules Triggered"


def evaluate_transaction(transaction: dict[str, Any]) -> dict[str, str]:
    amount = float(transaction["amount"])
    account_blacklisted = bool(transaction["account_blacklisted"])
    trans_type = str(transaction["trans_type"])

    if trans_type != "Real_time_transaction":
        return {
            "rules_triggered": RULE_NONE,
            "rules_explanation": "Non real-time transactions are approved by rule policy.",
            "decision": "Approved",
        }

    if account_blacklisted:
        return {
            "rules_triggered": RULE_BLACKLISTED_ACCOUNT,
            "rules_explanation": "Transaction blocked because account is blacklisted.",
            "decision": "Rejected",
        }

    if amount >= 100:
        return {
            "rules_triggered": RULE_REALTIME_HIGH_AMOUNT,
            "rules_explanation": "Real-time transaction amount is above threshold (>=100).",
            "decision": "Rejected",
        }

    return {
        "rules_triggered": RULE_NONE,
        "rules_explanation": "Real-time transaction passed current rules.",
        "decision": "Approved",
    }
