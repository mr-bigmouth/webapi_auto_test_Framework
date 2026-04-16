
# -*- coding: utf-8 -*-
"""
pytest全局配置：
1. fixture管理单Session
2. pytest_generate_tests 动态数据驱动
"""
import pytest
from base_client import BaseClient
from check_sale_api import CheckSaleApi
from data_loader import DataLoader
from config import *

# ===================== pytest夹具：单Session管理 =====================
@pytest.fixture(scope="function", autouse=False)
def client():
    """
    函数级夹具：每个用例创建一个独立的Session
    保证用例隔离，长流程状态唯一
    """
    with BaseClient(use_session=True) as cli:
        yield cli  # 用例执行
    # 自动关闭Session


@pytest.fixture(scope="function")
def check_api(client):
    """注入业务API实例"""
    return CheckSaleApi(client)

# ===================== 动态数据驱动钩子 =====================
def pytest_generate_tests(metafunc):
    """
    pytest底层钩子：动态生成测试用例
    用例参数包含 case_data 自动注入JSON数据
    fixturename是一个可选参数，用于指定要参数化的fixture
    """
    if "case_data" in metafunc.fixturenames:
        # 根据提供的数据类型， 加载测试数据， 这里只用json做示例，实际可扩展其他数据类型
        if DATA_TYPE == "json":
            test_data = DataLoader.load_json()
            # 自定义用例名称（测试报告更友好）
            case_ids = [item.get("case_name", f"case_{i}") for i, item in enumerate(test_data)] # 字典转枚举
            # 动态参数化 ，可实现一个用例文件中执行多条测试用例
            metafunc.parametrize("case_data", test_data, ids=case_ids)


# 结合以上 再封装一层夹具
@pytest.fixture(scope="function")
def case_runner(check_api):
    """
    把流程执行器也做成夹具
    自动注入 check_api，用例直接用，完全不标红
    """
    from flow_runner import FlowRunner
    return FlowRunner(check_api)