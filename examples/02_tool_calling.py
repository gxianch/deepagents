#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
示例 02: 工具调用基础

本示例演示如何为智能体添加工具，实现更强大的功能。

学习目标:
- 理解工具 (Tools) 的概念和作用
- 学会定义和注册自定义工具
- 掌握工具调用和参数传递
- 了解工具结果的格式化处理

核心概念:
1. 工具定义 - Python 函数 + 装饰器或字典格式
2. 工具参数 - 严格的参数定义和类型提示
3. 工具注册 - 通过 tools 参数传递给智能体
4. 工具调用 - 智能体自动决定何时调用工具
5. 工具结果 - 工具执行后返回给智能体的数据

本示例创建了一个数学计算器工具，让智能体能够执行复杂的数学运算。
"""

import math
import os
from typing import List, Dict, Any
from deepagents import create_deep_agent
from utils.config import (
    print_header,
    print_section,
    ensure_api_key,
    get_model_name,
    format_tool_result,
)


def basic_calculator(expression: str) -> Dict[str, Any]:
    """
    基础数学计算工具

    Args:
        expression: 数学表达式字符串，如 "2 + 3 * 4" 或 "10 / 3"

    Returns:
        包含计算结果的字典
    """
    try:
        # 安全的数学表达式求值
        # 允许的操作符: +, -, *, /, //, %, **, ()
        allowed_chars = set('0123456789+-*/(). ')
        if not all(c in allowed_chars for c in expression.replace(' ', '')):
            return {
                "success": False,
                "error": "表达式包含非法字符",
                "expression": expression
            }

        # 替换一些数学函数
        expression = expression.replace('^', '**')

        # 使用 eval 进行计算 (这里简化了安全检查)
        result = eval(expression)

        return {
            "success": True,
            "expression": expression,
            "result": result,
            "type": type(result).__name__
        }

    except ZeroDivisionError:
        return {
            "success": False,
            "error": "除零错误",
            "expression": expression
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "expression": expression
        }


def advanced_calculator(operation: str, numbers: List[float]) -> Dict[str, Any]:
    """
    高级数学计算工具

    Args:
        operation: 运算类型 (sum, avg, max, min, sqrt, pow, etc.)
        numbers: 数字列表

    Returns:
        计算结果
    """
    if not numbers:
        return {"success": False, "error": "数字列表不能为空"}

    operations = {
        "sum": sum(numbers),
        "avg": sum(numbers) / len(numbers),
        "average": sum(numbers) / len(numbers),
        "max": max(numbers),
        "min": min(numbers),
        "product": math.prod(numbers),
        "count": len(numbers),
    }

    # 处理需要单个数字的操作
    if operation in ["sqrt"]:
        if len(numbers) != 1:
            return {"success": False, "error": f"{operation} 操作需要单个数字"}
        result = math.sqrt(numbers[0])
        operations[operation] = result

    # 处理幂运算
    if operation == "pow":
        if len(numbers) != 2:
            return {"success": False, "error": "pow 操作需要两个数字"}
        result = math.pow(numbers[0], numbers[1])
        operations["pow"] = result

    if operation not in operations:
        return {
            "success": False,
            "error": f"不支持的操作: {operation}",
            "supported_operations": list(operations.keys())
        }

    return {
        "success": True,
        "operation": operation,
        "numbers": numbers,
        "result": operations[operation],
        "input_count": len(numbers)
    }


def main():
    """主函数 - 演示工具调用"""

    print_header("DeepAgents 示例 02: 工具调用基础")

    # 1. 验证环境
    print_section("1. 验证环境配置")
    ensure_api_key()
    print("✅ 环境配置验证通过")

    # 2. 定义工具
    print_section("2. 定义工具函数")

    # 创建工具列表
    tools = [
        {
            "name": "basic_calculator",
            "description": "计算数学表达式的值",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "数学表达式，如 '2 + 3 * 4'"
                    }
                },
                "required": ["expression"]
            }
        },
        {
            "name": "advanced_calculator",
            "description": "执行高级数学运算（求和、平均值、最大值等）",
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "description": "运算类型: sum, avg, max, min, sqrt, pow"
                    },
                    "numbers": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "数字列表"
                    }
                },
                "required": ["operation", "numbers"]
            }
        }
    ]

    print("工具列表:")
    for tool in tools:
        print(f"  • {tool['name']}: {tool['description']}")
        print(f"    参数: {', '.join(tool['required'])}")

    # 3. 创建系统提示词
    print_section("3. 配置系统提示词")

    system_prompt = """你是一个数学助手。你的任务是:
1. 当需要计算数学表达式时，使用 basic_calculator 工具
2. 当需要进行高级数学运算时，使用 advanced_calculator 工具
3. 始终解释你的计算过程
4. 对计算结果给出清晰的解释

可用工具:
- basic_calculator: 计算数学表达式
- advanced_calculator: 高级数学运算

请友好地与用户交流，用中文回答。"""

    print("✅ 系统提示词已配置")

    # 4. 创建带工具的智能体
    print_section("4. 创建智能体")

    agent = create_deep_agent(
        model=get_model_name(),
        tools=tools,
        system_prompt=system_prompt,
        name="math_assistant",
    )

    print("✅ 带工具的智能体创建成功")

    # 5. 测试场景 1: 基础计算
    print_section("5. 场景 1: 基础数学计算")

    messages = [{
        "role": "user",
        "content": "请计算: (15 + 25) * 3 / 2"
    }]

    print("用户请求:", messages[0]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 智能体响应:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 6. 测试场景 2: 高级运算
    print_section("6. 场景 2: 高级数学运算")

    messages.append({
        "role": "user",
        "content": "计算这些数字的平均值和标准差: 10, 20, 30, 40, 50"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 智能体响应:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 7. 测试场景 3: 复合计算
    print_section("7. 场景 3: 复合计算问题")

    messages.append({
        "role": "user",
        "content": "如果我有 1000 元，投资年化收益率为 8%，5 年后的总金额是多少？（复利计算）"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 智能体响应:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 8. 总结
    print_section("8. 总结")
    print("✅ 示例 02 完成!")
    print("\n关键学习点:")
    print("  1. 工具是扩展智能体功能的强大方式")
    print("  2. 工具需要清晰的参数定义和类型提示")
    print("  3. 智能体会自动决定何时调用工具")
    print("  4. 工具返回的结果会影响智能体的最终回答")
    print("  5. 可以组合多个工具实现复杂功能")
    print("\n💡 提示: 尝试修改工具参数或添加新的工具函数!")


if __name__ == "__main__":
    main()
