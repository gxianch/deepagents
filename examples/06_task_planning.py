#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
示例 06: 任务规划和管理

本示例演示如何使用 TodoListMiddleware 来实现任务分解、规划和进度跟踪。

学习目标:
- 理解任务规划的重要性
- 掌握 TodoListMiddleware 的使用方法
- 学习复杂任务的分解策略
- 理解进度跟踪和状态管理

核心概念:
1. TodoListMiddleware - 提供任务管理能力的中间件
2. 任务分解 - 将复杂问题拆分为可管理的子任务
3. 优先级管理 - 合理安排任务顺序
4. 进度跟踪 - 监控任务完成状态
5. 动态调整 - 根据实际情况调整计划

本示例创建一个项目规划助手，能够:
- 分析复杂项目需求
- 制定详细的执行计划
- 跟踪任务进度
- 动态调整计划
- 生成项目报告

注意: TodoListMiddleware 是示例中展示的概念，在实际使用时可能需要根据 deepagents 的实际 API 调整。
"""

import os
from datetime import datetime, timedelta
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


def create_todo_middleware():
    """
    创建任务规划中间件的占位实现

    在实际项目中，这里应该是 deepagents 提供的 TodoListMiddleware
    这里我们模拟其基本功能
    """
    # 模拟任务数据结构
    class TodoList:
        def __init__(self):
            self.tasks = []
            self.completed_tasks = []

        def add_task(self, title: str, description: str = "", priority: str = "medium"):
            task = {
                "id": len(self.tasks) + 1,
                "title": title,
                "description": description,
                "priority": priority,
                "status": "pending",
                "created_at": datetime.now().isoformat()
            }
            self.tasks.append(task)
            return task

        def complete_task(self, task_id: int):
            for task in self.tasks:
                if task["id"] == task_id:
                    task["status"] = "completed"
                    task["completed_at"] = datetime.now().isoformat()
                    self.completed_tasks.append(task)
                    self.tasks.remove(task)
                    break

        def list_tasks(self):
            return {
                "pending": self.tasks,
                "completed": self.completed_tasks
            }

    return TodoList()


def project_analyzer(requirements: str) -> Dict[str, Any]:
    """
    项目需求分析工具

    Args:
        requirements: 项目需求描述

    Returns:
        分析结果
    """
    # 简单的关键词分析
    keywords = {
        "前端": ["前端", "界面", "UI", "React", "Vue", "Angular"],
        "后端": ["后端", "API", "服务器", "数据库"],
        "认证": ["登录", "认证", "权限", "用户管理"],
        "支付": ["支付", "订单", "交易"],
        "移动端": ["App", "移动", "iOS", "Android"],
        "部署": ["部署", "上线", "运维", "监控"]
    }

    detected_features = []
    for feature, kwords in keywords.items():
        if any(kw in requirements for kw in kwords):
            detected_features.append(feature)

    # 估算项目复杂度
    complexity_score = len(detected_features) * 2
    if "前端" in detected_features and "后端" in detected_features:
        complexity_score += 3
    if "认证" in detected_features:
        complexity_score += 2
    if "支付" in detected_features:
        complexity_score += 3

    if complexity_score <= 5:
        complexity = "简单"
        estimated_days = 10
    elif complexity_score <= 10:
        complexity = "中等"
        estimated_days = 30
    else:
        complexity = "复杂"
        estimated_days = 60

    recommendations = [
        "建议采用敏捷开发方法",
        "优先实现核心功能",
        "定期进行代码评审",
        "建立持续集成流程"
    ]
    if complexity == "复杂":
        recommendations.extend([
            "考虑分阶段交付",
            "增加测试覆盖度",
            "加强项目管理"
        ])

    return {
        "success": True,
        "detected_features": detected_features,
        "complexity_score": complexity_score,
        "complexity_level": complexity,
        "estimated_days": estimated_days,
        "recommendation": recommendations
    }


def main():
    """主函数 - 演示任务规划和管理"""

    print_header("DeepAgents 示例 06: 任务规划和管理")

    # 1. 验证环境
    print_section("1. 验证环境配置")
    ensure_api_key()
    print("✅ 环境配置验证通过")

    # 2. 准备工作环境
    print_section("2. 准备工作环境")

    output_dir = create_output_dir("task_planning")
    plans_dir = os.path.join(output_dir, "plans")
    reports_dir = os.path.join(output_dir, "reports")

    os.makedirs(plans_dir, exist_ok=True)
    os.makedirs(reports_dir, exist_ok=True)

    print(f"输出目录: {output_dir}")
    print(f"计划目录: {plans_dir}")
    print(f"报告目录: {reports_dir}")

    # 3. 创建任务列表
    print_section("3. 初始化任务管理系统")

    todo_list = create_todo_middleware()

    # 添加一些初始任务
    initial_tasks = [
        ("需求分析", "收集和整理项目需求", "high"),
        ("技术选型", "确定技术栈和开发工具", "high"),
        ("架构设计", "设计系统架构和接口", "medium"),
        ("数据库设计", "设计数据模型和表结构", "medium"),
        ("API 开发", "开发后端接口", "high"),
        ("前端开发", "实现用户界面", "medium"),
        ("测试", "编写和执行测试用例", "medium"),
        ("部署", "配置生产环境", "low")
    ]

    for title, desc, priority in initial_tasks:
        todo_list.add_task(title, desc, priority)

    print("✅ 任务列表初始化完成")
    print(f"初始任务数: {len(todo_list.tasks)}")

    # 4. 定义工具
    print_section("4. 定义任务规划工具")

    tools = [
        {
            "name": "project_analyzer",
            "description": "分析项目需求，评估复杂度",
            "parameters": {
                "type": "object",
                "properties": {
                    "requirements": {
                        "type": "string",
                        "description": "详细的项目需求描述"
                    }
                },
                "required": ["requirements"]
            }
        },
        {
            "name": "task_planner",
            "description": "根据需求创建详细任务计划",
            "parameters": {
                "type": "object",
                "properties": {
                    "project_type": {
                        "type": "string",
                        "description": "项目类型"
                    },
                    "features": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "功能特性列表"
                    },
                    "team_size": {
                        "type": "integer",
                        "description": "团队规模"
                    }
                },
                "required": ["project_type", "features"]
            }
        }
    ]

    print("可用工具:")
    for tool in tools:
        print(f"  • {tool['name']}: {tool['description']}")

    # 5. 创建文件系统中间件
    print_section("5. 配置文件系统中间件")

    filesystem_middleware = FilesystemMiddleware(
        base_path=output_dir,
        allow_exec=False,
    )

    # 6. 定义系统提示词
    print_section("6. 配置系统提示词")

    system_prompt = f"""你是一个专业的项目规划助手，专门帮助团队制定详细的项目执行计划。

你的能力:
1. 分析项目需求和复杂度
2. 分解复杂任务为可管理子任务
3. 评估任务优先级和依赖关系
4. 生成详细的项目计划
5. 跟踪任务进度和状态

工作流程:
1. 分析项目需求
2. 评估项目复杂度
3. 制定任务分解方案
4. 生成详细计划文档
5. 跟踪执行进度

可用工具:
- project_analyzer: 分析项目需求
- task_planner: 制定任务计划

任务管理:
- 你有一个任务列表来跟踪所有待办事项
- 可以添加、标记完成、调整优先级
- 保持计划的可执行性和合理性

请:
- 提供详细的任务分解
- 评估每个任务的工作量
- 识别任务间的依赖关系
- 生成专业的项目计划文档
- 用中文友好交流

工作目录:
- 计划文档: {plans_dir}
- 进度报告: {reports_dir}"""

    print("✅ 系统提示词已配置")

    # 7. 创建智能体
    print_section("7. 创建项目规划助手")

    agent = create_deep_agent(
        model=get_model_name(),
        tools=tools,
        middleware=[filesystem_middleware],
        system_prompt=system_prompt,
        name="project_planner",
    )

    print("✅ 项目规划助手创建成功")

    # 8. 测试场景 1: 分析简单项目
    print_section("8. 场景 1: 分析简单项目")

    messages = [{
        "role": "user",
        "content": "我想开发一个简单的博客系统，包含文章发布、评论功能，需要用户注册登录。请帮我分析项目需求并制定计划。"
    }]

    print("用户请求:", messages[0]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        # 先分析需求
        analysis_result = project_analyzer(messages[0]['content'])
        print("\n📊 项目分析结果:")
        print(f"  检测功能: {', '.join(analysis_result['detected_features'])}")
        print(f"  复杂度: {analysis_result['complexity_level']}")
        print(f"  预计工期: {analysis_result['estimated_days']} 天")

        # 然后生成任务计划
        result = agent.invoke({"messages": messages})
        print("\n✅ 项目规划:")
        print(f"  {result}")

        # 显示当前任务列表
        tasks = todo_list.list_tasks()
        print(f"\n📋 当前待办任务 ({len(tasks['pending'])} 个):")
        for task in tasks['pending']:
            print(f"  • {task['title']} (优先级: {task['priority']})")

    except Exception as e:
        print(f"❌ 错误: {e}")

    # 9. 测试场景 2: 复杂项目规划
    print_section("9. 场景 2: 复杂项目规划")

    messages.append({
        "role": "user",
        "content": "我要开发一个电商平台，包含商品管理、购物车、支付、订单管理、库存管理、用户管理、数据分析等功能。需要前端、后端和移动端。请制定详细的项目计划。"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        # 分析复杂项目
        analysis_result = project_analyzer(messages[-1]['content'])
        print("\n📊 项目分析结果:")
        print(f"  检测功能: {', '.join(analysis_result['detected_features'])}")
        print(f"  复杂度: {analysis_result['complexity_level']}")
        print(f"  预计工期: {analysis_result['estimated_days']} 天")

        # 生成详细计划
        result = agent.invoke({"messages": messages})
        print("\n✅ 项目规划:")
        print(f"  {result}")

    except Exception as e:
        print(f"❌ 错误: {e}")

    # 10. 测试场景 3: 调整计划
    print_section("10. 场景 3: 动态调整计划")

    messages.append({
        "role": "user",
        "content": "根据之前的计划，我发现用户认证部分比预期复杂，请重新调整优先级，将用户认证相关的任务提前，并增加额外的开发时间。"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在调整计划...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 计划调整:")
        print(f"  {result}")

        # 显示更新后的任务列表
        tasks = todo_list.list_tasks()
        print(f"\n📋 调整后的待办任务 ({len(tasks['pending'])} 个):")
        for task in tasks['pending'][:5]:  # 只显示前5个
            print(f"  • {task['title']} (优先级: {task['priority']})")

    except Exception as e:
        print(f"❌ 错误: {e}")

    # 11. 生成项目计划文档
    print_section("11. 生成项目计划文档")

    try:
        plan_content = f"""# 项目执行计划

## 项目概述
- 创建时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 项目类型: Web 应用系统
- 预计工期: {analysis_result.get('estimated_days', 30)} 天

## 功能特性
{chr(10).join(f'- {feature}' for feature in analysis_result.get('detected_features', []))}

## 任务分解

### 阶段一: 需求与设计 (预计 5-7 天)
"""

        tasks = todo_list.list_tasks()
        for task in tasks['pending'][:3]:
            plan_content += f"- {task['title']}: {task['description']}\n"

        plan_content += "\n### 阶段二: 核心开发 (预计 15-20 天)\n"
        for task in tasks['pending'][3:6]:
            plan_content += f"- {task['title']}: {task['description']}\n"

        plan_content += "\n### 阶段三: 测试与部署 (预计 5-7 天)\n"
        for task in tasks['pending'][6:]:
            plan_content += f"- {task['title']}: {task['description']}\n"

        plan_content += f"""
## 风险管理
- 技术风险: 中等
- 进度风险: 低
- 质量风险: 低

## 后续建议
{chr(10).join(f'- {rec}' for rec in analysis_result.get('recommendation', []))}
"""

        plan_file = os.path.join(plans_dir, "project_plan.md")
        with open(plan_file, 'w', encoding='utf-8') as f:
            f.write(plan_content)

        print(f"✅ 项目计划文档已生成: {plan_file}")

    except Exception as e:
        print(f"❌ 文档生成错误: {e}")

    # 12. 检查生成的文件
    print_section("12. 检查生成的文件")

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

    # 13. 总结
    print_section("13. 总结")
    print("✅ 示例 06 完成!")
    print("\n关键学习点:")
    print("  1. 任务分解是管理复杂项目的关键")
    print("  2. 优先级管理帮助合理安排资源")
    print("  3. 动态调整计划适应变化")
    print("  4. 进度跟踪确保项目按时交付")
    print("  5. 文档化计划便于团队协作")
    print("\n💡 提示: 在实际项目中，TodoListMiddleware 可能需要根据 deepagents 的实际 API 进行调整!")
