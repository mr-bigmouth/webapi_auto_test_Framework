# -*- coding: utf-8 -*-
"""
测试用例层：纯夹具驱动，无任何手动导入，IDE 完全不标红
"""

##-----


def test_check_sale_full_flow(case_data, check_api, case_runner):
    """
    支票出售完整流程测试
    :param case_data: 数据驱动自动注入
    :param check_api: 业务API夹具
    :param case_runner: 流程执行器夹具（基于上面两个夹具）
    """
    case_runner.run_flow(case_data)

    # 最终断言
    assert check_api.ctx.get("order_id") is not None, "订单ID获取失败"
    assert check_api.ctx.get("task_id") is not None, "任务ID获取失败"
    print("\n✅ 长流程执行完成！")


"""
现在框架完全基于 pytest 原生生态构建，
所有核心对象（客户端、业务 API、流程执行器）都通过 fixture 进行依赖注入；
测试用例只做断言，不做实例化；数据驱动通过 pytest_generate_tests 底层钩子实现；
分层清晰、无硬编码、无手动实例化，是标准的企业级自动化架构。
"""