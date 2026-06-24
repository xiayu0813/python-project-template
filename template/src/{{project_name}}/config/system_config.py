from common import DataBaseModel

class SystemConfig(DataBaseModel):
    """系统配置类"""

    log_level: str = "DEBUG" # 日志级别
