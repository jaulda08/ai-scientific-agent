"""Logging configuration."""

import os
import sys
from loguru import logger

# Remove default handler
logger.remove()

# Add console handler
log_level = os.getenv("LOG_LEVEL", "INFO")
logger.add(
    sys.stderr,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
    level=log_level,
    colorize=True,
)

# Add file handler
log_dir = "logs"
os.makedirs(log_dir, exist_ok=True)
logger.add(
    f"{log_dir}/scientific_agent.log",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function} - {message}",
    level="DEBUG",
    rotation="500 MB",
    retention="7 days",
)


def get_logger(name: str):
    """Get a logger instance.
    
    Args:
        name: Logger name (usually __name__)
        
    Returns:
        Logger instance
    """
    return logger.bind(name=name)
