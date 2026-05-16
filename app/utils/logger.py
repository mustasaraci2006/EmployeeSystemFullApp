import os
import logging
from logging.handlers import RotatingFileHandler


def setup_logger(app):
    if not os.path.exists(('logs')):
        os.makedirs('logs')

    # Rotating files => max 10mb per file, 10 backup files
    file_handler = RotatingFileHandler('logs/app.log',
                                       maxBytes=10240000, backupCount=10)

    formatter = logging.Formatter(
        '[%(asctime)s] [%(levelname)s] %(message)s [in %(pathname)s:%(lineno)d]'
    )
    #[2024-06-01 12:00:00] [INFO] This is a log message [in /path/to/file.py:10]
    file_handler.setFormatter(formatter)
    #Set level base: Info, Warning, Error, Critical
    file_handler.setLevel(logging.INFO)

    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)

    app.logger.info('API Started Successfully')