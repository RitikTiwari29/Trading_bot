import logging
import os

# Create logs folder if it doesn't exist
if not os.path.exists("logs"):
    os.makedirs("logs")

# Configure logging
logging.basicConfig(
    filename="logs/trading.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("TradingBot")


def log_request(data):
    logger.info(f"REQUEST : {data}")


def log_response(data):
    logger.info(f"RESPONSE : {data}")


def log_error(error):
    logger.error(f"ERROR : {error}")