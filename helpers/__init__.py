# scraping_engine/helpers/__init__.py

import sys
from loguru import logger


logger.remove()
logger.add(sys.stderr, format="{level} - {message}", level="TRACE")
logger.add("data/logger.log", format="{time} - {level} - {message}", level="TRACE")
logger.info("Logging has started")
