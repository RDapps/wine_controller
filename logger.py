"""
Logging for the Wine Controller.

Creates:

logs/
    controller.log
    errors.log
    temperature.csv
"""

import csv
import logging
from pathlib import Path
from logging.handlers import TimedRotatingFileHandler

# ---------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------

LOG_FOLDER = Path("logs")
LOG_FOLDER.mkdir(exist_ok=True)

LOG_RETENTION_DAYS = 30

# ---------------------------------------------------------------------
# CONTROLLER LOGGER
# ---------------------------------------------------------------------

controller_logger = logging.getLogger("controller")
controller_logger.setLevel(logging.INFO)

controller_handler = TimedRotatingFileHandler(
    LOG_FOLDER / "controller.log",
    when="midnight",
    interval=1,
    backupCount=LOG_RETENTION_DAYS,
    encoding="utf-8"
)

controller_handler.setFormatter(
    logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(message)s"
    )
)

controller_logger.addHandler(controller_handler)
controller_logger.propagate = False

# ---------------------------------------------------------------------
# ERROR LOGGER
# ---------------------------------------------------------------------

error_logger = logging.getLogger("errors")
error_logger.setLevel(logging.ERROR)

error_handler = TimedRotatingFileHandler(
    LOG_FOLDER / "errors.log",
    when="midnight",
    interval=1,
    backupCount=LOG_RETENTION_DAYS,
    encoding="utf-8"
)

error_handler.setFormatter(
    logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(message)s"
    )
)

error_logger.addHandler(error_handler)
error_logger.propagate = False

# ---------------------------------------------------------------------
# CONSOLE LOGGER
# ---------------------------------------------------------------------

console_logger = logging.getLogger("console")
console_logger.setLevel(logging.INFO)

console_handler = logging.StreamHandler()

console_handler.setFormatter(
    logging.Formatter("%(message)s")
)

console_logger.addHandler(console_handler)
console_logger.propagate = False

# ---------------------------------------------------------------------
# TEMPERATURE CSV
# ---------------------------------------------------------------------

temperature_file = LOG_FOLDER / "temperature.csv"

if not temperature_file.exists():

    with open(
        temperature_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow(
            [
                "Timestamp",
                "Temperature",
                "Target",
                "Heater"
            ]
        )


def log_temperature(
    temperature: float,
    target: float,
    heater_on: bool,
    timestamp: str
):
    """
    Append one temperature reading to the CSV file.
    """

    with open(
        temperature_file,
        "a",
        newline="",
        encoding="utf-8"
    ) as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow(
            [
                timestamp,
                f"{temperature:.2f}",
                f"{target:.2f}",
                "ON" if heater_on else "OFF"
            ]
        )