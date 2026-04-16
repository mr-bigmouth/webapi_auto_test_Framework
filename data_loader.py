# -*- coding: utf-8 -*-
"""
数据加载器：统一读取测试数据（当前支持JSON，可扩展YAML/MySQL）
"""
import json
from config import *


class DataLoader:
    @staticmethod
    def load_json(file_path: str = DATA_PATH):
        """加载JSON格式用例数据"""
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            raise Exception(f"JSON数据加载失败：{str(e)}")