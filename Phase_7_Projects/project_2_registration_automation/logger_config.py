
import logging
import os
import sys

os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("RegistrationAutomation")
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:

    file_handler = logging.FileHandler(
        "logs/automation.log",
        mode="a",
        encoding="utf-8"
    )

    console_handler = logging.StreamHandler(sys.stdout)

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

