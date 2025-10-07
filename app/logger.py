import logging
from logging.handlers import RotatingFileHandler
import os

LOG_DIR = "logs"
LOG_FILE = "fastapi_app.log"
MAX_BYTES = 10 * 1024 * 1024  # 10 MB per file
BACKUP_COUNT = 5  # keep last 5 log files

os.makedirs(LOG_DIR, exist_ok=True)

logger = logging.getLogger("fastapi_app")
logger.setLevel(logging.INFO)

# Rotating file handler
file_handler = RotatingFileHandler(
    os.path.join(LOG_DIR, LOG_FILE),
    maxBytes=MAX_BYTES,
    backupCount=BACKUP_COUNT,
    encoding="utf-8"
)

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)
file_handler.setFormatter(formatter)

# Avoid adding multiple handlers in reloads
if not logger.hasHandlers():
    logger.addHandler(file_handler)

# Optional: also log INFO+ to console
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)
