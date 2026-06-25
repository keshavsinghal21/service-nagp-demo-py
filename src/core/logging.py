import logging
import sys
from datetime import datetime

LOG_FORMAT = (
    '{"time":"%(asctime)s", '
    '"level":"%(levelname)s", '
    '"message":"%(message)s"}'
)

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format=LOG_FORMAT,
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )

    return logging.getLogger("src")