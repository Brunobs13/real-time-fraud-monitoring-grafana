from __future__ import annotations

import logging
import time
from datetime import datetime, timezone

from faker import Faker

from .database import create_table_if_missing, insert_transaction
from .generator import generate_transaction
from .rules import evaluate_transaction


LOGGER = logging.getLogger(__name__)


class FraudMonitoringPipeline:
    def __init__(self, conn, batch_size: int, sleep_seconds: int) -> None:
        self.conn = conn
        self.batch_size = batch_size
        self.sleep_seconds = sleep_seconds
        self.faker = Faker()

    def bootstrap(self) -> None:
        create_table_if_missing(self.conn)

    def run_once(self) -> int:
        inserted = 0
        for _ in range(self.batch_size):
            transaction = generate_transaction(self.faker)
            rule_result = evaluate_transaction(transaction)
            timestamp_utc = datetime.now(timezone.utc)

            insert_transaction(
                conn=self.conn,
                timestamp_utc=timestamp_utc,
                transaction=transaction,
                decision=rule_result,
            )
            inserted += 1

        LOGGER.info("Inserted %s transactions.", inserted)
        return inserted

    def run_forever(self) -> None:
        LOGGER.info(
            "Starting fraud monitoring ingestion loop: batch_size=%s, sleep_seconds=%s",
            self.batch_size,
            self.sleep_seconds,
        )
        while True:
            self.run_once()
            time.sleep(self.sleep_seconds)
