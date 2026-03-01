from __future__ import annotations

import random
from typing import Any

from faker import Faker


MERCHANT_CATEGORIES = [
    "Retail",
    "Electronics",
    "Clothing",
    "Groceries",
    "Pharmacy",
    "Entertainment",
    "Dining",
    "Travel",
    "Utilities",
    "Healthcare",
]

CARD_TYPES = {"visa": "visa", "mastercard": "mastercard"}
TRANSACTION_TYPES = ["Real_time_transaction", "settlements", "dispute"]
CARD_PRESENCE = ["Present", "Not Present"]


def generate_transaction(fake: Faker, rnd: random.Random | None = None) -> dict[str, Any]:
    randomizer = rnd or random
    card_type = randomizer.choice(list(CARD_TYPES.keys()))

    return {
        "uniq_id": fake.uuid4(),
        "trans_type": randomizer.choice(TRANSACTION_TYPES),
        "amount": round(randomizer.uniform(10.0, 1000.0), 2),
        "amount_crr": round(randomizer.uniform(10.0, 1000.0), 2),
        "account_holder_name": fake.name(),
        "card_presense": randomizer.choice(CARD_PRESENCE),
        "merchant_category": randomizer.choice(MERCHANT_CATEGORIES),
        "card_type": card_type,
        "card_id": fake.credit_card_number(card_type=CARD_TYPES[card_type]),
        "account_id": fake.uuid4(),
        "account_blacklisted": randomizer.choice([True, False]),
    }
