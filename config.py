# -*- coding: utf-8 -*-
"""
全局配置文件：所有固定参数统一管理
"""
import os

# ===================== API服务配置 =====================
BASE_URL = "http://127.0.0.1:8080"  # 被测服务地址
TOKEN = "TEST_AUTH_TOKEN_2025"     # 全局令牌

# ===================== 请求超时/重试配置 =====================
REQUEST_TIMEOUT = 10  # 接口超时时间（秒）
MAX_RETRY = 3         # 最大重试次数
RETRY_STATUS_CODES = [500, 502, 503, 504]  # 重试的状态码
RETRY_METHODS = ["GET", "POST"]           # 允许重试的请求方法

# ===================== 数据驱动配置 =====================
DATA_TYPE = "json"  # 数据源类型
DATA_PATH = os.path.join(os.path.dirname(__file__), "test_data/test_salue_data.json")

# ===================== 日志配置 =====================
LOG_LEVEL = "INFO"
