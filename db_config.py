"""Legacy compatibility module for notebook imports.

Production code uses `src/fraud_monitoring/config.py`.
"""

from __future__ import annotations

import os


DB_HOST = os.getenv("DB_HOST", "")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "postgres")
DB_USER = os.getenv("DB_USER", "")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
