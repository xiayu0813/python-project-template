
from loguru import logger
from common import logger_config, data_path
from config import SystemConfig


def main():
    system_config = SystemConfig.from_file(data_path / "config.json")
    logger.info(f"系统配置: {system_config.to_dict()}")

if __name__ == "__main__":
    logger_config()
    logger.info("main start")
    main()
    logger.info("main end")
