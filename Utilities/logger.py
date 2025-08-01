import logging

class Log_Maker:
    @staticmethod
    def log_gen():
        logger = logging.getLogger("demoblaze_logger")
        if not logger.hasHandlers():
            logger.setLevel(logging.INFO)

            # File handler
            file_handler = logging.FileHandler(".\\logs\\demoblaze.log")
            file_handler.setFormatter(logging.Formatter('%(asctime)s:%(levelname)s:%(message)s'))

            # Console handler
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(logging.Formatter('%(asctime)s:%(levelname)s:%(message)s'))

            # Add handlers
            logger.addHandler(file_handler)
            logger.addHandler(console_handler)

        return logger  # ✅ Always return the logger
