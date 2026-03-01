"""Backward-compatible entrypoint for fraud monitoring ingestion."""

from __future__ import annotations

from pathlib import Path
import sys


ROOT_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from fraud_monitoring.main import main  # noqa: E402


if __name__ == "__main__":
    main()
