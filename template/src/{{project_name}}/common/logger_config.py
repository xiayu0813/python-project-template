################################################################
# Filename: logger_config.py
# Project: common
# Created Date: 2025-09-14 09:36:26
# Author: xiayu
# -----
# Last Modified: 2025-10-26 21:56:43
# Modified By: xiayu
# -----
# Copyright (c) 2025 XJTU
################################################################
from rich.console import Console
import argparse
from loguru import logger
from .project_config import log_path
import os

console = Console()

def rich_sink(message):
    record = message.record
    if record["level"].name == "ERROR":
        console.print(f"[bold red]{message}[/bold red]",end="")
    elif record["level"].name == "WARNING":
        console.print(f"[yellow]{message}[/yellow]",end="")
    else:
        console.print(message,end="")

def logger_config():
    logger.remove()
    
    if not os.path.exists(log_path):
        os.makedirs(log_path)
        
    # 添加文件输出
    logger.add(
        log_path / "log.txt",
        level="INFO",
        rotation="10 MB",
        retention="7 days",
        encoding="utf-8",
    )
    
    parser = argparse.ArgumentParser(description="Log level control")
    parser.add_argument(
        "--log-level",
        type=str,
        default="INFO",
        choices=["TRACE", "DEBUG", "INFO", "SUCCESS", "WARNING", "ERROR", "CRITICAL"],
        help="Set the log level",
    )
    args = parser.parse_args()

    # 根据命令行设置的级别
    logger.add(rich_sink, level=args.log_level, enqueue=True)
