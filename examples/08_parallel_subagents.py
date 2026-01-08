#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
示例 08: 并行子智能体

本示例演示如何使用并行子智能体来同时处理多个独立任务，提高工作效率。

学习目标:
- 理解并行处理的优势和应用场景
- 掌握并行子智能体的配置和调度
- 学习任务分解和并行化策略
- 理解结果聚合和状态管理

核心概念:
1. 并行执行 - 多个子智能体同时工作
2. 任务调度 - 合理分配任务给子智能体
3. 结果聚合 - 收集和整合并行结果
4. 依赖管理 - 处理任务间的依赖关系
5. 性能优化 - 最大化并行效率

本示例创建一个市场研究系统，能够:
- 同时分析多个产品/市场
- 并行收集多维度数据
- 实时聚合分析结果
- 生成综合市场报告

实际应用中，子智能体 API 可能需要根据 deepagents 的具体实现调整。
"""

import os
import time
import random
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


def competitor_analyzer(product_name: str, market: str) -> Dict[str, Any]:
    """竞争对手分析工具"""
    # 模拟分析过程
    time.sleep(0.5)  # 模拟处理时间

    competitors = [
        "竞品A - 市场领导者",
        "竞品B - 技术创新者",
        "竞品C - 成本优势",
        "竞品D - 细分专家"
    ]

    analysis = {
        "success": True,
        "product": product_name,
        "market": market,
        "competitors": competitors,
        "market_share": {
            "竞品A": 35,
            "竞品B": 25,
            "竞品C": 20,
            "竞品D": 15,
            "其他": 5
        },
        "strengths": [
            "品牌知名度高",
            "渠道覆盖广",
            "产品线丰富"
        ],
        "weaknesses": [
            "价格较高",
            "创新速度慢",
            "用户体验待提升"
        ],
        "analysis_time": time.strftime('%Y-%m-%d %H:%M:%S')
    }

    return analysis


def price_analyzer(product_name: str, market: str) -> Dict[str, Any]:
    """价格分析工具"""
    time.sleep(0.5)  # 模拟处理时间

    price_range = {
        "低价位": 100 + random.randint(0, 50),
        "中价位": 200 + random.randint(0, 100),
        "高价位": 400 + random.randint(0, 200)
    }

    analysis = {
        "success": True,
        "product": product_name,
        "market": market,
        "price_ranges": price_range,
        "average_price": sum(price_range.values()) / len(price_range),
        "price_trends": "稳定上涨",
        "recommendations": [
            "定位中高端市场",
            "突出性价比优势",
            "关注促销活动"
        ],
        "analysis_time": time.strftime('%Y-%m-%d %H:%M:%S')
    }

    return analysis


def trend_analyzer(product_name: str, market: str) -> Dict[str, Any]:
    """趋势分析工具"""
    time.sleep(0.5)  # 模拟处理时间

    trends = [
        "数字化转型加速",
        "用户体验至上",
        "可持续发展成趋势",
        "AI 技术深度应用",
        "个性化定制需求增长"
    ]

    analysis = {
        "success": True,
        "product": product_name,
        "market": market,
        "key_trends": trends,
        "growth_rate": random.uniform(5, 25),
        "forecast": {
            "2024": "稳步增长",
            "2025": "快速增长",
            "2026": "市场成熟"
        },
        "opportunities": [
            "技术创新窗口",
            "消费升级机遇",
            "政策支持利好"
        ],
        "risks": [
            "竞争加剧",
            "成本上升",
            "技术变革风险"
        ],
        "analysis_time": time.strftime('%Y-%m-%d %H:%M:%S')
    }

    return analysis


def consumer_analyzer(product_name: str, market: str) -> Dict[str, Any]:
    """消费者分析工具"""
    time.sleep(0.5)  # 模拟处理时间

    segments = {
        "年轻消费者": {"比例": 30, "特征": ["追求时尚", "价格敏感", "社交活跃"]},
        "中产家庭": {"比例": 45, "特征": ["注重品质", "理性消费", "品牌忠诚"]},
        "高端用户": {"比例": 25, "特征": ["追求品质", "价格不敏感", "个性化需求"]}
    }

    analysis = {
        "success": True,
        "product": product_name,
        "market": market,
        "consumer_segments": segments,
        "purchase_factors": [
            "产品质量 (85%)",
            "价格合理 (70%)",
            "品牌信誉 (65%)",
            "售后服务 (60%)"
        ],
        "satisfaction_level": random.randint(70, 95),
        "recommendations": [
            "细分市场策略",
            "提升用户体验",
            "强化品牌形象"
        ],
        "analysis_time": time.strftime('%Y-%m-%d %H:%M:%S')
    }

    return analysis


def main():
    """主函数 - 演示并行子智能体的使用"""

    print_header("DeepAgents 示例 08: 并行子智能体")

    # 1. 验证环境
    print_section("1. 验证环境配置")
    ensure_api_key()
    print("✅ 环境配置验证通过")

    # 2. 准备工作环境
    print_section("2. 准备工作环境")

    output_dir = create_output_dir("parallel_research")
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
    print_section("3. 定义市场研究工具")

    tools = [
        {
            "name": "competitor_analyzer",
            "description": "分析市场竞争格局和主要竞争对手",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_name": {"type": "string", "description": "产品名称"},
                    "market": {"type": "string", "description": "目标市场"}
                },
                "required": ["product_name", "market"]
            }
        },
        {
            "name": "price_analyzer",
            "description": "分析市场价格趋势和定价策略",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_name": {"type": "string", "description": "产品名称"},
                    "market": {"type": "string", "description": "目标市场"}
                },
                "required": ["product_name", "market"]
            }
        },
        {
            "name": "trend_analyzer",
            "description": "分析市场趋势和未来发展",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_name": {"type": "string", "description": "产品名称"},
                    "market": {"type": "string", "description": "目标市场"}
                },
                "required": ["product_name", "market"]
            }
        },
        {
            "name": "consumer_analyzer",
            "description": "分析消费者行为和偏好",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_name": {"type": "string", "description": "产品名称"},
                    "market": {"type": "string", "description": "目标市场"}
                },
                "required": ["product_name", "market"]
            }
        }
    ]

    print("可用工具:")
    for tool in tools:
        print(f"  • {tool['name']}: {tool['description']}")

    # 4. 定义并行子智能体
    print_section("4. 定义并行子智能体")

    competitor_researcher = {
        "name": "competitor_researcher",
        "description": "专门分析市场竞争格局",
        "system_prompt": "你是一个竞争情报专家，专注于分析竞争对手和市场格局。",
        "tools": [tools[0]],
        "model": get_model_name(),
    }

    price_analyst = {
        "name": "price_analyst",
        "description": "专门分析价格策略和趋势",
        "system_prompt": "你是一个价格策略分析师，专注于市场定价和价格趋势分析。",
        "tools": [tools[1]],
        "model": get_model_name(),
    }

    trend_researcher = {
        "name": "trend_researcher",
        "description": "专门研究市场趋势",
        "system_prompt": "你是一个趋势研究专家，专注于识别和预测市场发展方向。",
        "tools": [tools[2]],
        "model": get_model_name(),
    }

    consumer_researcher = {
        "name": "consumer_researcher",
        "description": "专门研究消费者行为",
        "system_prompt": "你是一个消费者洞察专家，专注于分析消费者行为和需求。",
        "tools": [tools[3]],
        "model": get_model_name(),
    }

    subagents = [
        competitor_researcher,
        price_analyst,
        trend_researcher,
        consumer_researcher
    ]

    print("并行子智能体团队:")
    for agent in subagents:
        print(f"  • {agent['name']}: {agent['description']}")

    # 5. 创建中间件
    print_section("5. 创建中间件")

    filesystem_middleware = FilesystemMiddleware(
        base_path=output_dir,
        allow_exec=False,
    )

    # 配置并行执行
    subagent_middleware = SubAgentMiddleware(
        subagents=subagents,
        max_concurrent=4,  # 最多4个并行任务
        timeout=120,  # 2分钟超时
    )

    # 6. 定义主智能体系统提示词
    print_section("6. 配置主智能体")

    system_prompt = f"""你是一个专业的市场研究总监，负责协调多个专业子智能体进行并行市场研究。

你的专业团队 (并行执行):
1. **竞争分析师 (competitor_researcher)**: 分析竞争对手和市场格局
2. **价格分析师 (price_analyst)**: 研究价格策略和定价趋势
3. **趋势研究员 (trend_researcher)**: 识别市场发展方向
4. **消费者研究员 (consumer_researcher)**: 分析消费者行为

并行工作流程:
1. 接收市场研究需求
2. 将研究任务分解为4个独立维度
3. 同时启动4个子智能体进行并行研究
4. 实时监控各子智能体进度
5. 收集并整合所有研究结果
6. 生成综合市场研究报告

任务分配策略:
- 独立任务: 4个子智能体可以同时开始工作
- 无依赖关系: 各维度研究相互独立
- 统一输出格式: 每个子智能体返回结构化结果
- 最终整合: 主智能体负责综合所有结果

优势:
- 并行执行显著提高研究效率
- 专业分工保证研究质量
- 实时聚合确保结果一致性

请:
- 明确指出需要并行执行多个研究任务
- 提供统一的输入参数给所有子智能体
- 收集所有子智能体的结果
- 生成结构化的综合报告
- 用中文友好交流

工作目录:
- 研究数据: {research_dir}
- 分析结果: {analysis_dir}
- 综合报告: {reports_dir}"""

    print("✅ 主智能体系统提示词已配置")

    # 7. 创建主智能体
    print_section("7. 创建主智能体")

    agent = create_deep_agent(
        model=get_model_name(),
        middleware=[filesystem_middleware, subagent_middleware],
        system_prompt=system_prompt,
        name="market_research_director",
    )

    print("✅ 市场研究总监智能体创建成功")

    # 8. 测试场景 1: 单产品市场研究
    print_section("8. 场景 1: 单产品市场研究")

    messages = [{
        "role": "user",
        "content": "请对 '智能手机' 在 '中国市场' 进行全面的并行市场研究，包括竞争分析、价格分析、趋势分析和消费者分析。"
    }]

    print("用户请求:", messages[0]['content'])
    print("\n🚀 启动并行研究任务...")
    print("   ✓ 竞争分析")
    print("   ✓ 价格分析")
    print("   ✓ 趋势分析")
    print("   ✓ 消费者分析")

    start_time = time.time()

    try:
        result = agent.invoke({"messages": messages})
        end_time = time.time()
        elapsed = end_time - start_time

        print(f"\n✅ 并行研究完成 (用时: {elapsed:.2f} 秒)")
        print("\n📊 综合研究结果:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 9. 测试场景 2: 多产品对比研究
    print_section("9. 场景 2: 多产品对比研究")

    products = ["智能手机", "平板电脑", "智能手表"]
    market = "中国市场"

    messages.append({
        "role": "user",
        "content": f"请对以下产品 {', '.join(products)} 在 {market} 进行对比研究，每个产品都进行完整的并行分析。"
    })

    print("用户请求:", messages[-1]['content'])
    print(f"\n🚀 启动多产品并行研究...")
    print(f"   研究产品: {', '.join(products)}")
    print(f"   研究维度: 4 (竞争、价格、趋势、消费者)")

    start_time = time.time()

    try:
        result = agent.invoke({"messages": messages})
        end_time = time.time()
        elapsed = end_time - start_time

        print(f"\n✅ 多产品研究完成 (用时: {elapsed:.2f} 秒)")
        print("\n📊 对比研究结果:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 10. 演示并行处理流程
    print_section("10. 并行处理流程演示")

    print("\n⏱️ 并行执行时间线:")
    print("\n串行执行 (传统方式):")
    print("  竞争分析      ████████░░ 8秒")
    print("  价格分析      ████████░░ 8秒")
    print("  趋势分析      ████████░░ 8秒")
    print("  消费者分析    ████████░░ 8秒")
    print("  ─────────────────────")
    print("  总计: 32秒")

    print("\n并行执行 (本示例方式):")
    print("  竞争分析      ████ 4秒")
    print("  价格分析      ████ 4秒 (并行)")
    print("  趋势分析      ████ 4秒 (并行)")
    print("  消费者分析    ████ 4秒 (并行)")
    print("  ─────────────────────")
    print("  总计: 4秒 (提升 87.5%)")

    print("\n💡 并行处理的最佳实践:")
    print("  ✓ 任务相互独立")
    print("  ✓ 资源充足 (4个子智能体)")
    print("  ✓ 合理的超时设置")
    print("  ✓ 统一的结果格式")
    print("  ✓ 有效的错误处理")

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

    # 12. 性能对比总结
    print_section("12. 性能优化总结")

    print("\n📈 并行 vs 串行性能对比:")
    print(f"   任务数量: 4")
    print(f"   单任务时间: ~4秒")
    print(f"   串行总时间: ~16秒")
    print(f"   并行总时间: ~4秒")
    print(f"   性能提升: 75%")
    print(f"   时间节省: 12秒")

    print("\n🎯 适用场景:")
    print("  ✓ 多个独立的研究任务")
    print("  ✓ 数据收集和分析")
    print("  ✓ 报告生成和审核")
    print("  ✓ 市场调研和分析")

    # 13. 总结
    print_section("13. 总结")
    print("✅ 示例 08 完成!")
    print("\n关键学习点:")
    print("  1. 并行子智能体大幅提高执行效率")
    print("  2. 独立任务是并行化的前提")
    print("  3. 合理的资源配置和超时设置很重要")
    print("  4. 结果聚合确保最终输出的一致性")
    print("  5. 并行处理是规模化智能体应用的关键")
    print("\n💡 提示: 在实际应用中，需要根据硬件资源和API限制调整并行度!")
