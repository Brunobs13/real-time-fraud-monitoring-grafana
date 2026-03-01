from __future__ import annotations

import argparse
import logging

from .config import AppSettings, RuntimeSettings, validate_settings
from .database import connect_database
from .pipeline import FraudMonitoringPipeline


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Real-time fraud monitoring ingestion process.")
    parser.add_argument("--once", action="store_true", help="Run a single batch and exit.")
    parser.add_argument("--batch-size", type=int, default=None, help="Override BATCH_SIZE.")
    parser.add_argument("--sleep-seconds", type=int, default=None, help="Override SLEEP_SECONDS.")
    return parser


def main() -> None:
    args = _parser().parse_args()

    settings = AppSettings.from_env()
    runtime = settings.runtime

    if args.batch_size is not None:
        runtime = RuntimeSettings(
            batch_size=args.batch_size,
            sleep_seconds=runtime.sleep_seconds,
            log_level=runtime.log_level,
        )

    if args.sleep_seconds is not None:
        runtime = RuntimeSettings(
            batch_size=runtime.batch_size,
            sleep_seconds=args.sleep_seconds,
            log_level=runtime.log_level,
        )

    settings = AppSettings(database=settings.database, runtime=runtime)

    validate_settings(settings)
    logging.basicConfig(level=getattr(logging, settings.runtime.log_level, logging.INFO))

    conn = connect_database(settings.database)
    try:
        pipeline = FraudMonitoringPipeline(
            conn=conn,
            batch_size=settings.runtime.batch_size,
            sleep_seconds=settings.runtime.sleep_seconds,
        )
        pipeline.bootstrap()

        if args.once:
            pipeline.run_once()
            return

        pipeline.run_forever()
    finally:
        conn.close()


if __name__ == "__main__":
    main()
