import logging
import os
from datetime import datetime
from core.config_manager import config

def setup_logger():
    """Prism의 통합 로깅 시스템 설정"""
    log_level_str = config.get("logging.level", "INFO")
    log_level = getattr(logging, log_level_str.upper(), logging.INFO)
    
    logger = logging.getLogger("Prism")
    logger.setLevel(log_level)
    
    formatter = logging.Formatter(
        '[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # 콘솔 핸들러 (사용자용)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # 파일 핸들러 (기록용)
    if config.get("logging.save_to_file", True):
        log_file = config.get("logging.log_file", "logs/prism.log")
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger

logger = setup_logger()
