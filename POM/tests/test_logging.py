from POM.logger_config import logger


def test_logging_example():

    print("\n========== LOGGING TEST STARTED ==========")

    logger.debug("This is a debug message")
    logger.info("Test execution started")
    logger.info("Opening application")
    logger.info("Entering username")
    logger.info("Entering password")
    logger.warning("This is a warning message")
    logger.error("This is an error message")

    logger.info("Test execution completed")

    print("========== LOGGING TEST COMPLETED ==========\n")

    assert True