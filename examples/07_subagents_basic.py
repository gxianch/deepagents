#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
示例 07: 子智能体基础

本示例演示如何使用 SubAgentMiddleware 来创建和使用子智能体。

学习目标:
- 理解子智能体的概念和优势
- 掌握子智能体的定义和配置
- 学习任务委派和上下文管理
- 理解子智能体与主智能体的协作方式

核心概念:
1. SubAgent - 子智能体的定义和配置
2. SubAgentMiddleware - 管理子智能体的中间件
3. 任务委派 - 主智能体将任务分配给子智能体
4. 上下文隔离 - 每个子智能体有独立的上下文
5. 结果聚合 - 收集子智能体的执行结果

本示例创建一个研究助手系统，包含:
- 主智能体: 协调和整合
- 研究子智能体: 专门负责信息收集
- 分析子智能体: 专门负责数据分析
- 写作子智能体: 专门负责报告生成
"""

import os
from typing import List, Dict, Any
from deepagents import create_deep_agent
from deepagents.middleware.subagents import SubAgentMiddleware
from deepagents.middleware.filesystem import FilesystemMiddleware
from utils.config import (
    print_header,
    print_section,
    ensure_api_key,
    get_model_name,
    create_output_dir,
)


def data_analyzer(data: List[float], analysis_type: str) -> Dict[str, Any]:
    """数据分析工具"""
    if not data:
        return {"success": False, "error": "数据不能为空"}

    import statistics
    import math

    results = {
        "mean": statistics.mean(data),
        "median": statistics.median(data),
        "mode": statistics.mode(data) if len(set(data)) < len(data) else "无",
        "std": statistics.stdev(data) if len(data) > 1 else 0,
        "min": min(data),
        "max": max(data),
        "range": max(data) - min(data),
        "count": len(data)
    }

    if analysis_type not in results:
        return {
            "success": False,
            "error": f"不支持的分析类型: {analysis_type}",
            "supported": list(results.keys())
        }

    return {
        "success": True,
        "analysis_type": analysis_type,
        "data": data,
        "result": results[analysis_type]
    }


def content_writer(topic: str, content_type: str, key_points: List[str]) -> str:
    """内容写作工具"""
    templates = {
        "report": f"""# {topic} 分析报告

## 执行摘要
本文档对 {topic} 进行了全面分析。

## 主要发现
{chr(10).join(f"- {point}" for point in key_points)}

## 详细分析
{chr(10).join(f"### {i+1}. {point}" for i, point in enumerate(key_points))}

## 结论与建议
基于以上分析，我们提出以下建议：
{chr(10).join(f"{i+1}. {point}" for i, point in enumerate(key_points))}
""",
        "summary": f"""# {topic} 总结

{chr(10).join(f"- {point}" for point in key_points)}

**总结**: {topic} 是一个重要的话题，需要持续关注和改进。
""",
        "outline": f"""# {topic} 大纲

## 1. 引言
{topic} 的背景和重要性

## 2. 主要内容
{chr(10).join(f"### 2.{i+1} {point}" for i, point in enumerate(key_points))}

## 3. 结论
总结和展望
"""
    }

    if content_type not in templates:
        return f"不支持的内容类型: {content_type}"

    return templates[content_type]


def main():
    """主函数 - 演示子智能体的使用"""

    print_header("DeepAgents 示例 07: 子智能体基础")

    # 1. 验证环境
    print_section("1. 验证环境配置")
    ensure_api_key()
    print("✅ 环境配置验证通过")

    # 2. 准备工作环境
    print_section("2. 准备工作环境")

    output_dir = create_output_dir("subagents_examples")
    research_dir = os.path.join(output_dir, "research")
    analysis_dir = os.path.join(output_dir, "analysis")
    reports_dir = os.path.join(output_dir, "reports")

    os.makedirs(research_dir, exist_ok=True)
    os.makedirs(analysis_dir, exist_ok=True)
    os.makedirs(reports_dir, exist_ok=True)

    print(f"输出目录: {output_dir}")
    print(f"研究目录: {research_dir}")
    print(f"分析目录: {analysis_dir}")
    print(f"报告目录: {reports_dir}")

    # 3. 定义工具
    print_section("3. 定义工具")

    tools = [
        {
            "name": "data_analyzer",
            "description": "对数据进行统计分析",
            "parameters": {
                "type": "object",
                "properties": {
                    "data": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "要分析的数据列表"
                    },
                    "analysis_type": {
                        "type": "string",
                        "description": "分析类型: mean, median, mode, std, min, max, range, count"
                    }
                },
                "required": ["data", "analysis_type"]
            }
        },
        {
            "name": "content_writer",
            "description": "根据要点生成文档",
            "parameters": {
                "type": "object",
                "properties": {
                    "topic": {
                        "type": "string",
                        "description": "文档主题"
                    },
                    "content_type": {
                        "type": "string",
                        "description": "内容类型: report, summary, outline"
                    },
                    "key_points": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "关键要点列表"
                    }
                },
                "required": ["topic", "content_type", "key_points"]
            }
        }
    ]

    print("可用工具:")
    for tool in tools:
        print(f"  • {tool['name']}: {tool['description']}")

    # 4. 定义子智能体
    print_section("4. 定义子智能体")

    # 研究子智能体
    researcher_subagent = {
        "name": "researcher",
        "description": "专门负责信息收集和研究",
        "system_prompt": """你是一个专业的研究员。你的任务是：
1. 收集和分析相关信息
2. 整理研究发现
3. 识别关键趋势和模式
4. 提供数据支持的观点

请保持客观、严谨，基于事实进行分析。""",
        "tools": tools,  # 继承主智能体的工具
        "model": get_model_name(),
    }

    # 分析子智能体
    analyst_subagent = {
        "name": "analyst",
        "description": "专门负责数据分析和处理",
        "system_prompt": """你是一个数据分析专家。你的任务是：
1. 对收集的数据进行深度分析
2. 应用统计方法提取洞察
3. 识别数据中的模式和趋势
4. 提供量化的分析结果

请使用数据说话，提供准确的分析结果。""",
        "tools": [tools[0]],  # 只需要数据分析工具
        "model": get_model_name(),
    }

    # 写作子智能体
    writer_subagent = {
        "name": "writer",
        "description": "专门负责文档写作和报告生成",
        "system_prompt": """你是一个专业的技术写作者。你的任务是：
1. 将复杂信息转化为易懂的文档
2. 创建结构清晰、逻辑严密的报告
3. 突出重点和关键发现
4. 提供可执行的建议

请确保文档专业、清晰、有说服力。""",
        "tools": [tools[1]],  # 只需要写作工具
        "model": get_model_name(),
    }

    subagents = [researcher_subagent, analyst_subagent, writer_subagent]

    print("子智能体列表:")
    for agent in subagents:
        print(f"  • {agent['name']}: {agent['description']}")

    # 5. 创建中间件
    print_section("5. 创建中间件")

    filesystem_middleware = FilesystemMiddleware(
        base_path=output_dir,
        allow_exec=False,
    )

    subagent_middleware = SubAgentMiddleware(
        subagents=subagents,
        max_concurrent=3,
        timeout=60,
    )

    # 6. 定义主智能体系统提示词
    print_section("6. 配置主智能体")

    system_prompt = f"""你是一个高级研究协调员，专门负责协调多个子智能体完成复杂的研究任务。

你的子智能体团队:
1. **研究员 (researcher)**: 收集信息和进行研究
2. **分析师 (analyst)**: 处理数据并提供量化分析
3. **写作者 (writer)**: 生成专业的报告文档

工作流程:
1. 分析用户需求，确定所需的研究类型
2. 将任务分解并委派给合适的子智能体
3. 监控子智能体的工作进度
4. 整合子智能体的结果
5. 生成最终的综合报告

委派原则:
- 信息收集 -> 委派给研究员
- 数据分析 -> 委派给分析师
- 文档写作 -> 委派给写作者
- 复杂任务 -> 可能需要多个子智能体协作

请:
- 清晰地描述任务要求
- 提供必要的上下文信息
- 协调子智能体的工作
- 确保最终结果的完整性和一致性
- 用中文友好交流

工作目录:
- 研究结果: {research_dir}
- 分析报告: {analysis_dir}
- 最终文档: {reports_dir}"""

    print("✅ 主智能体系统提示词已配置")

    # 7. 创建主智能体
    print_section("7. 创建主智能体")

    agent = create_deep_agent(
        model=get_model_name(),
        middleware=[filesystem_middleware, subagent_middleware],
        system_prompt=system_prompt,
        name="research_coordinator",
    )

    print("✅ 研究协调员智能体创建成功")

    # 8. 测试场景 1: 简单研究任务
    print_section("8. 场景 1: 简单研究任务")

    messages = [{
        "role": "user",
        "content": "请研究 '人工智能在教育领域的应用'，并生成一份简要报告。"
    }]

    print("用户请求:", messages[0]['content'])
    print("\n🤖 主智能体正在协调任务...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 研究结果:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 9. 测试场景 2: 数据分析任务
    print_section("9. 场景 2: 数据分析任务")

    messages.append({
        "role": "user",
        "content": "分析以下学生成绩数据：[85, 92, 78, 90, 88, 95, 82, 79, 91, 87]，并生成详细的统计分析报告。"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 主智能体正在协调数据分析...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 分析结果:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 10. 测试场景 3: 综合研究任务
    print_section("10. 场景 3: 综合研究任务")

    messages.append({
        "role": "user",
        "content": "请全面研究 '远程工作的优缺点'，包括数据收集、影响分析和总结报告三个部分。"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 主智能体正在启动综合研究...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 综合研究结果:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 11. 检查生成的文件
    print_section("11. 检查生成的文件")

    for root, dirs, files in os.walk(output_dir):
        for file in files:
            if file.endswith('.md') or file.endswith('.txt'):
                filepath = os.path.join(root, file)
                rel_path = os.path.relpath(filepath, output_dir)
                print(f"\n📄 {rel_path}:")
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if len(content) > 200:
                            print(content[:200] + "...")
                        else:
                            print(content)
                except Exception as e:
                    print(f"读取错误: {e}")

    # 12. 演示子智能体直接调用（模拟）
    print_section("12. 子智能体工作流程演示")

    print("\n模拟子智能体协作过程:")
    print("\n1️⃣ 主智能体接收任务")
    print("   - 分析: '研究人工智能在教育领域的应用'")
    print("   - 决策: 需要研究员、分析师和写作者协作")

    print("\n2️⃣ 委派给研究员子智能体")
    print("   - 任务: 收集 AI 教育应用的相关信息")
    print("   - 输出: 研究发现和资料清单")

    print("\n3️⃣ 委派给分析师子智能体")
    print("   - 任务: 分析收集到的数据")
    print("   - 输出: 统计分析结果")

    print("\n4️⃣ 委派给写作者子智能体")
    print("   - 任务: 生成最终报告")
    print("   - 输出: 结构化的研究报告")

    print("\n5️⃣ 主智能体整合结果")
    print("   - 合并各子智能体的输出")
    print("   - 生成完整的最终报告")

    # 13. 总结
    print_section("13. 总结")
    print("✅ 示例 07 完成!")
    print("\n关键学习点:")
    print("  1. 子智能体将复杂任务分解为专业化的子任务")
    print("  2. 每个子智能体有独立的能力和上下文")
    print("  3. 主智能体负责协调和整合工作")
    print("  4. 子智能体可以并行工作提高效率")
    print("  5. 上下文隔离保证子智能体的独立性")
    print("\n💡 提示: 在实际使用中，子智能体 API 可能会根据 deepagents 的实际实现有所调整!")
