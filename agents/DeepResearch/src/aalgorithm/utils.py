import os
import sys
import json
from loguru import logger
from dotenv import load_dotenv
from datetime import datetime
from urllib.parse import urlparse

# Configure logger
logger.remove()
logger.add(
    sys.stderr,
    format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <level>{message}</level>",
)

# Load environment variables from .env file
load_dotenv()


def get_current_date() -> str:
    """获取当前日期字符串"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")