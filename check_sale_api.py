# -*- coding: utf-8 -*-
"""
支票出售业务API层：封装单个接口，上下文存储中间参数
"""
from base_client import BaseClient
import logging

logger = logging.getLogger(__name__)

class CheckSaleApi:
    def __init__(self, client: BaseClient):
        self.client = client  # 组合持有客户端（非继承，可发送请求）
        self.ctx = {}         # 全局上下文：存储流程中间参数（task_id/order_id）

    def push_task(self, data: dict):
        """步骤1：推送任务"""
        return self.client.request("POST", "/api/push_task", json=data)

    def order_confirm(self, data: dict):
        """步骤2：订单确认（自动携带上一步的task_id）"""
        data["task_id"] = self.ctx.get("task_id", "")
        logger.info(f"✅ 订单确认携带参数 task_id：{self.ctx.get('task_id')}")
        return self.client.request("POST", "/api/order_confirm", json=data)

    def submit_order(self, data: dict):
        """步骤3：提交订单（自动携带order_id）"""
        data["order_id"] = self.ctx.get("order_id", "")
        return self.client.request("POST", "/api/submit_order", json=data)

    def cancel_order(self, data: dict):
        """取消订单（自动携带order_id）"""
        data["order_id"] = self.ctx.get("order_id", "")
        return self.client.request("POST", "/api/cancel_order", json=data)