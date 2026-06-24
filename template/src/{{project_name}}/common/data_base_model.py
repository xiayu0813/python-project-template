################################################################
# Filename: data_base_model.py
# Project: common
# Description: 
# Created Date: 2026-06-04 15:14:21
# Author: xiayu
# -----
# Last Modified: 2026-06-04 15:15:11
# Modified By: xiayu
# -----
# Copyright (c) 2026 XJTU
################################################################

from typing import Dict
from pathlib import Path
from pydantic import BaseModel

class DataBaseModel(BaseModel):
    def to_dict(self) -> Dict:
        return self.model_dump()

    def to_file(self, file_path: str | Path) -> None:
        path = Path(file_path)
        try:
            path.write_text(self.model_dump_json(indent=2), encoding="utf-8")
        except Exception as e:
            raise IOError(f"写入配置文件失败: {e}")

    @classmethod
    def from_file(cls, file_path: str | Path):
        path = Path(file_path)
        try:
            content = path.read_text(encoding="utf-8")
            return cls.model_validate_json(content)
        except Exception as e:
            raise IOError(f"读取配置文件失败: {e}")