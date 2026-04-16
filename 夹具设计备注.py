import pytest
"""
对于夹具 好的设计很重要
一般是通过以下原则设计夹具
避免：循环依赖！
"""

@pytest.fixture
def config(): pass

@pytest.fixture
def client(config): pass  # 依赖config

@pytest.fixture
def auth(client): pass     # 依赖client

#! 用例：只依赖最终夹具
def test_flow(auth): pass

"""
# 查看夹具执行计划
pytest --setup-show test_file.py

# 查看夹具依赖图
pytest --fixtures-per-test

# 显示详细执行信息
pytest -v -s --tb=short
"""


