# utils.py
from datetime import datetime
import logging

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("renewal_manager.log"),
            logging.StreamHandler()
        ]
    )

def days_until(date_str: str) -> int:
    """Returns days until renewal date (can be negative)"""
    try:
        renewal_date = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        return (renewal_date - datetime.now(renewal_date.tzinfo)).days
    except Exception:
        return 999  # far future if parsing fails