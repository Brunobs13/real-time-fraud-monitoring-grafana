from __future__ import annotations

from datetime import datetime
from typing import Any

import psycopg2
from psycopg2.extensions import connection as PGConnection

from .config import DatabaseSettings


def connect_database(settings: DatabaseSettings) -> PGConnection:
    return psycopg2.connect(
        host=settings.host,
        port=settings.port,
        dbname=settings.name,
        user=settings.user,
        password=settings.password,
    )


def create_table_if_missing(conn: PGConnection) -> None:
    with conn.cursor() as cur:
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS banking_data (
                id SERIAL PRIMARY KEY,
                timestamp TIMESTAMPTZ NOT NULL,
                uniq_id UUID NOT NULL,
                trans_type VARCHAR(50) NOT NULL,
                amount DECIMAL(10, 2) NOT NULL,
                amount_crr DECIMAL(10, 2) NOT NULL,
                account_holder_name VARCHAR(100) NOT NULL,
                card_presense VARCHAR(50) NOT NULL,
                merchant_category VARCHAR(50) NOT NULL,
                card_type VARCHAR(50) NOT NULL,
                card_id VARCHAR(20) NOT NULL,
                account_id UUID NOT NULL,
                account_blacklisted BOOLEAN NOT NULL,
                rules_triggered VARCHAR(100),
                rules_explanation VARCHAR(255),
                decision VARCHAR(100)
            );
            """
        )
    conn.commit()


def insert_transaction(
    conn: PGConnection,
    timestamp_utc: datetime,
    transaction: dict[str, Any],
    decision: dict[str, str],
) -> None:
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO banking_data (
                timestamp, uniq_id, trans_type, amount, amount_crr,
                account_holder_name, card_presense, merchant_category,
                card_type, card_id, account_id, account_blacklisted,
                rules_triggered, rules_explanation, decision
            )
            VALUES (
                %s, %s, %s, %s, %s,
                %s, %s, %s,
                %s, %s, %s, %s,
                %s, %s, %s
            )
            """,
            (
                timestamp_utc,
                transaction["uniq_id"],
                transaction["trans_type"],
                transaction["amount"],
                transaction["amount_crr"],
                transaction["account_holder_name"],
                transaction["card_presense"],
                transaction["merchant_category"],
                transaction["card_type"],
                transaction["card_id"],
                transaction["account_id"],
                transaction["account_blacklisted"],
                decision["rules_triggered"],
                decision["rules_explanation"],
                decision["decision"],
            ),
        )
    conn.commit()
