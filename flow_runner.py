# -*- coding: utf-8 -*-
"""
流程执行引擎：读取JSON步骤，自动调度API方法，存储上下文
"""
import logging
from check_sale_api import CheckSaleApi

logger = logging.getLogger(__name__)


class FlowRunner:
    def __init__(self, api: CheckSaleApi):
        self.api = api
        self.ctx = api.ctx  # 共享业务层上下文

    def run_step(self, step: dict):
        """执行单一步骤"""
        api_method = step["api"]          # 要调用的API方法名：push_task/order_confirm
        req_data = step.get("data", {})   # 请求参数
        save_fields = step.get("save", [])# 需要保存到上下文的字段

        logger.info(f"\n======= 执行步骤：{api_method} =======")
        # 反射调用API方法 读取数据中指定的调用步骤方法名<--> API类中指定的方法
        func = getattr(self.api, api_method)
        resp = func(req_data)

        # 成功则保存参数到上下文
        if resp["code"] == 200 and save_fields:
            for field in save_fields:
                self.ctx[field] = resp["data"].get(field)
                logger.info(f"✅ 上下文存储：{field} = {self.ctx[field]}")

        return resp

    def run_flow(self, case_data: dict):
        """执行完整流程"""
        steps = case_data["steps"]
        for step in steps:
            self.run_step(step)