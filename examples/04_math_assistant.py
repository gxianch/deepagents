#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
示例 04: 数学助手 - 多工具协作

本示例演示如何结合多个工具和文件系统操作，构建一个实用的数学助手应用。

学习目标:
- 学会组合多个工具实现复杂功能
- 掌握工具与文件系统中间件的协作
- 理解结果持久化和历史记录
- 学习问题求解的逐步分解过程

核心概念:
1. 多工具协作 - 组合计算工具和文件系统工具
2. 结果持久化 - 将计算结果保存到文件
3. 历史记录 - 维护计算历史和状态
4. 工作流程 - 完整的问题求解流程
5. 错误处理 - 优雅地处理计算错误

本示例创建一个综合数学助手，能够:
- 解决数学问题
- 保存解题过程
- 生成数学报告
- 维护计算历史
"""

import os
import json
import math
from datetime import datetime
from typing import List, Dict, Any
from deepagents import create_deep_agent
from deepagents.middleware.filesystem import FilesystemMiddleware
from utils.config import (
    print_header,
    print_section,
    ensure_api_key,
    get_model_name,
    create_output_dir,
)


def calculator(expression: str) -> Dict[str, Any]:
    """数学表达式计算工具"""
    try:
        # 安全检查
        allowed_chars = set('0123456789+-*/(). ')
        if not all(c in allowed_chars for c in expression.replace(' ', '')):
            return {
                "success": False,
                "error": "表达式包含非法字符",
                "expression": expression
            }

        # 计算结果
        result = eval(expression)

        return {
            "success": True,
            "expression": expression,
            "result": result,
            "type": type(result).__name__,
            "timestamp": datetime.now().isoformat()
        }

    except ZeroDivisionError:
        return {
            "success": False,
            "error": "除零错误",
            "expression": expression,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "expression": expression,
            "timestamp": datetime.now().isoformat()
        }


def statistical_calculator(data: List[float], operation: str) -> Dict[str, Any]:
    """统计计算工具"""
    if not data:
        return {"success": False, "error": "数据列表不能为空"}

    operations = {
        "mean": sum(data) / len(data),
        "median": sorted(data)[len(data) // 2],
        "mode": max(set(data), key=data.count) if data else None,
        "std": math.sqrt(sum((x - sum(data) / len(data)) ** 2 for x in data) / len(data)),
        "variance": sum((x - sum(data) / len(data)) ** 2 for x in data) / len(data),
        "sum": sum(data),
        "min": min(data),
        "max": max(data),
        "count": len(data),
    }

    if operation not in operations:
        return {
            "success": False,
            "error": f"不支持的操作: {operation}",
            "supported": list(operations.keys())
        }

    return {
        "success": True,
        "operation": operation,
        "data": data,
        "result": operations[operation],
        "timestamp": datetime.now().isoformat()
    }


def main():
    """主函数 - 演示多工具协作的数学助手"""

    print_header("DeepAgents 示例 04: 数学助手 - 多工具协作")

    # 1. 验证环境
    print_section("1. 验证环境配置")
    ensure_api_key()
    print("✅ 环境配置验证通过")

    # 2. 准备工作环境
    print_section("2. 准备工作环境")

    output_dir = create_output_dir("math_assistant_output")
    calculations_dir = os.path.join(output_dir, "calculations")
    reports_dir = os.path.join(output_dir, "reports")

    os.makedirs(calculations_dir, exist_ok=True)
    os.makedirs(reports_dir, exist_ok=True)

    print(f"输出目录: {output_dir}")
    print(f"计算目录: {calculations_dir}")
    print(f"报告目录: {reports_dir}")

    # 3. 定义工具
    print_section("3. 定义工具")

    tools = [
        {
            "name": "calculator",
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
            "name": "statistical_calculator",
            "description": "对数据列表执行统计计算",
            "parameters": {
                "type": "object",
                "properties": {
                    "data": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "数字列表"
                    },
                    "operation": {
                        "type": "string",
                        "description": "统计操作: mean, median, mode, std, variance, sum, min, max, count"
                    }
                },
                "required": ["data", "operation"]
            }
        }
    ]

    print("可用工具:")
    for tool in tools:
        print(f"  • {tool['name']}: {tool['description']}")

    # 4. 创建文件系统中间件
    print_section("4. 配置文件系统中间件")

    filesystem_middleware = FilesystemMiddleware(
        base_path=output_dir,
        allow_exec=False,
        max_file_size=1024 * 1024,
    )

    # 5. 定义系统提示词
    print_section("5. 配置系统提示词")

    system_prompt = f"""你是一个专业的数学助手，专门帮助用户解决数学问题和统计分析。

你的能力:
1. 计算数学表达式 - 使用 calculator 工具
2. 执行统计分析 - 使用 statistical_calculator 工具
3. 保存计算结果到文件
4. 生成数学报告

工作流程:
1. 理解用户的数学问题
2. 选择合适的工具进行计算
3. 保存计算过程和结果到文件
4. 生成清晰的解题报告

请:
- 详细解释每个计算步骤
- 保存重要的计算结果
- 生成易读的报告文件
- 用中文友好交流

文件保存目录:
- 计算结果: {calculations_dir}/
- 数学报告: {reports_dir}/"""

    print("✅ 系统提示词已配置")

    # 6. 创建智能体
    print_section("6. 创建数学助手智能体")

    agent = create_deep_agent(
        model=get_model_name(),
        tools=tools,
        middleware=[filesystem_middleware],
        system_prompt=system_prompt,
        name="math_assistant",
    )

    print("✅ 数学助手智能体创建成功")

    # 7. 测试场景 1: 基础计算
    print_section("7. 场景 1: 基础数学计算")

    messages = [{
        "role": "user",
        "content": "计算圆的面积，半径为 5。请保存计算过程到文件。"
    }]

    print("用户请求:", messages[0]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 智能体响应:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 8. 测试场景 2: 统计分析
    print_section("8. 场景 2: 统计分析")

    messages.append({
        "role": "user",
        "content": "分析学生成绩数据：[85, 92, 78, 90, 88, 95, 82, 79]，计算平均分、标准差，并生成报告。"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 智能体响应:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 9. 测试场景 3: 复合问题
    print_section("9. 场景 3: 复合数学问题")

    messages.append({
        "role": "user",
        "content": "某商店第一天卖出 100 件商品，第二天比第一天多卖出 20%，第三天比第二天少卖出 10%。计算三天的总销量，并生成完整的销售分析报告。"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 智能体响应:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 10. 检查生成的文件
    print_section("10. 检查生成的文件")

    for root, dirs, files in os.walk(output_dir):
        for file in files:
            filepath = os.path.join(root, file)
            rel_path = os.path.relpath(filepath, output_dir)
            print(f"📄 {rel_path}")
            if file.endswith('.md') or file.endswith('.txt'):
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if len(content) > 200:
                            print(f"   内容预览: {content[:200]}...")
                        else:
                            print(f"   内容: {content}")
                except Exception as e:
                    print(f"   读取错误: {e}")

    # 11. 总结
    print_section("11. 总结")
    print("✅ 示例 04 完成!")
    print("\n关键学习点:")
    print("  1. 多工具协作可以实现复杂功能")
    print("  2. 工具与文件系统中间件可以无缝配合")
    print("  3. 结果持久化是智能体的重要能力")
    print("  4. 清晰的工作流程让智能体更可靠")
    print("  5. 错误处理和用户反馈很重要")
    print("\n💡 提示: 尝试扩展更多数学功能和报告格式!")
