import logging
import os
import sys

os.makedirs("POM/logs", exist_ok=True)

logger = logging.getLogger("PlaywrightLogger")
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:

    # Save logs to file
    file_handler = logging.FileHandler(
        "POM/logs/automation.log",
        mode="a"
    )

    # Display logs in terminal
    console_handler = logging.StreamHandler(sys.stdout)

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)