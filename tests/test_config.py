from __future__ import annotations

import os
import unittest
from unittest.mock import patch

from fraud_monitoring.config import AppSettings, validate_settings


class TestConfig(unittest.TestCase):
    @patch.dict(
        os.environ,
        {
            "DB_HOST": "localhost",
            "DB_PORT": "5432",
            "DB_NAME": "postgres",
            "DB_USER": "postgres",
            "DB_PASSWORD": "secret",
            "BATCH_SIZE": "5",
            "SLEEP_SECONDS": "3",
            "LOG_LEVEL": "INFO",
        },
        clear=True,
    )
    def test_load_settings_from_env(self) -> None:
        settings = AppSettings.from_env()
        self.assertEqual(settings.database.host, "localhost")
        self.assertEqual(settings.database.port, 5432)
        self.assertEqual(settings.runtime.batch_size, 5)

    @patch.dict(os.environ, {"DB_HOST": "", "DB_USER": "", "DB_PASSWORD": ""}, clear=True)
    def test_validate_settings_rejects_missing_required_fields(self) -> None:
        settings = AppSettings.from_env()
        with self.assertRaises(ValueError):
            validate_settings(settings)
