# -*- coding: utf-8 -*-
"""
底层HTTP请求客户端：统一封装请求、重试、超时、日志、Session
"""
import logging
import requests
import urllib3
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from config import *

# 关闭SSL警告
urllib3.disable_warnings()
# 日志配置
logging.basicConfig(level=LOG_LEVEL, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


class BaseClient:
    def __init__(self, base_url: str = BASE_URL, use_session: bool = False):
        """
        初始化客户端
        :param base_url: 基础接口地址
        :param use_session: 是否启用长连接（单Session）
        """
        self.base_url = base_url.rstrip("/")
        self.use_session = use_session
        self.session = None
        self._token = TOKEN
        # 默认请求头
        self.headers = {"Content-Type": "application/json"}
        # 初始化长连接
        if self.use_session:
            self._init_session_with_retry()

    def _init_session_with_retry(self):
        """初始化Session，并配置重试机制（企业级标准）"""
        self.session = requests.Session()
        self.session.verify = False

        # 重试策略
        retry_strategy = Retry(
            total=MAX_RETRY,
            backoff_factor=0.5,  # 重试间隔：0.5s → 1s → 2s
            status_forcelist=RETRY_STATUS_CODES,
            allowed_methods=RETRY_METHODS
        )

        # 挂载适配器,为请求会话提供通用的HTTP和HTTPS网址
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        logger.info("✅ 单Session初始化完成，已开启重试机制")

    def set_token(self, token: str):
        """动态设置Token"""
        self._token = token

    def request(self, method: str, path: str, **kwargs):
        """
        统一请求入口（支持所有请求方法）
        :param method: 请求方式 GET/POST/PUT/DELETE
        :param path: 接口路径
        :return: 标准化响应结果
        """
        # 拼接完整URL
        full_url = path if path.startswith("http") else f"{self.base_url}{path}"
        # 请求头拷贝（避免污染全局）
        req_headers = kwargs.pop("headers", self.headers.copy())

        # 自动注入Token
        if self._token:
            req_headers["Authorization"] = f"Bearer {self._token}"

        # 日志：打印请求信息
        logger.info(f"🔴 请求地址：{full_url}")
        logger.info(f"🔴 请求方式：{method}")
        logger.info(f"🔴 请求参数：{kwargs.get('json', {})}")

        try:
            # 长连接模式
            if self.use_session and self.session:
                resp = self.session.request(
                    method=method.upper(),
                    url=full_url,
                    headers=req_headers,
                    timeout=REQUEST_TIMEOUT,** kwargs
                )
            # 短连接模式
            else:
                resp = requests.request(
                    method=method.upper(),
                    url=full_url,
                    headers=req_headers,
                    timeout=REQUEST_TIMEOUT,
                    verify=False,** kwargs
                )

            # 解析响应
            try:
                res_data = resp.json()
            except:
                res_data = resp.text

            # 日志：打印响应
            logger.info(f"🟢 响应状态：{resp.status_code}")
            logger.info(f"🟢 响应数据：{res_data}")

            return {
                "code": resp.status_code,
                "data": res_data,
                "response": resp
            }

        except Exception as e:
            # 异常日志
            logger.error(f"🔴 请求异常：{str(e)}", exc_info=True)
            return {
                "code": -1,
                "data": str(e),
                "response": None
            }

    def close(self):
        """关闭Session，释放资源"""
        if self.session:
            self.session.close()
            logger.info("✅ Session已关闭")

    # 上下文管理器（with语法）
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
