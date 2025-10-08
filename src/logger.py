import os
import logging
import logging.handlers
import colorlog


def setup_logger(name):
    logger = logging.getLogger(name)

    # đảm bảo thư mục logs tồn tại
    os.makedirs("logs", exist_ok=True)
    level = logging.DEBUG

    formatter = logging.Formatter(
        "%(asctime)s - %(module)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Format có màu
    formatter = colorlog.ColoredFormatter(
        "%(white)s%(asctime)s | "
        "%(log_color)s%(levelname)-s%(reset)s | "
        "%(yellow)s%(module)s%(reset)s | "
        "%(message_log_color)s%(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        log_colors={
            "DEBUG": "white",
            "INFO": "green",
            "WARNING": "yellow",
            "ERROR": "red",
            "CRITICAL": "bold_red",
        },
        secondary_log_colors={
            "message": {
                "ERROR": "red",
                "CRITICAL": "bold_red",
                "WARNING": "yellow",
            }
        },
    )

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    rotate_file_handler = logging.handlers.RotatingFileHandler(
        "logs/addon.log",
        mode="a",
        maxBytes=32 * 1024,
        backupCount=10,
        encoding="utf-8",
        delay=True,
        errors=None,
    )
    file_formatter = logging.Formatter(
        "%(asctime)s - %(module)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    rotate_file_handler.setFormatter(file_formatter)

    logger.setLevel(level)
    logger.addHandler(console_handler)
    logger.addHandler(rotate_file_handler)

    return logger
