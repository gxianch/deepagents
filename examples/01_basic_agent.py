#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
示例 01: 第一个智能体 - 基本对话

本示例演示如何创建最简单的 DeepAgents 智能体，进行基本的对话交互。

学习目标:
- 理解 create_deep_agent() 的基本用法
- 掌握智能体的创建和调用流程
- 了解消息格式和处理方式

核心概念:
1. create_deep_agent() - 创建智能体的主要工厂函数
2. 消息格式 - 使用 messages 列表传递对话历史
3. invoke() 方法 - 调用智能体执行任务
"""

import os
from deepagents import create_deep_agent
from utils.config import (
    print_header,
    print_section,
    ensure_api_key,
    get_model_name,
    get_temperature,
)


def main():
    """主函数 - 演示基本智能体创建和调用"""

    print_header("DeepAgents 示例 01: 第一个智能体")

    # 1. 验证环境配置
    print_section("1. 验证环境配置")
    ensure_api_key()
    print("✅ 环境配置验证通过")

    # 2. 定义系统提示词
    print_section("2. 配置系统提示词")
    system_prompt = """你是一个友好的人工智能助手。
    你的任务是回答用户的问题，提供准确、有用的信息。
    请保持回答简洁明了，使用中文交流。"""

    print("系统提示词:")
    print(f"  {system_prompt}\n")

    # 3. 创建智能体
    print_section("3. 创建智能体")

    # 获取模型配置
    model = get_model_name()
    temperature = get_temperature()

    print(f"使用模型: {model}")
    print(f"温度参数: {temperature}")

    # 创建基本智能体 - 不包含任何工具
    agent = create_deep_agent(
        model=model,
        system_prompt=system_prompt,
        name="basic_assistant",
    )

    print("✅ 智能体创建成功")

    # 4. 准备对话历史
    print_section("4. 准备对话消息")

    messages = [
        {
            "role": "user",
            "content": "你好，请介绍一下你自己"
        }
    ]

    print("用户消息:")
    for msg in messages:
        print(f"  角色: {msg['role']}")
        print(f"  内容: {msg['content']}\n")

    # 5. 调用智能体
    print_section("5. 调用智能体")

    try:
        print("🤖 智能体正在思考...")
        result = agent.invoke({"messages": messages})

        print("✅ 智能体响应:")
        print(f"  {result}")

    except Exception as e:
        print(f"❌ 调用失败: {e}")
        print(f"错误类型: {type(e).__name__}")

    # 6. 多轮对话示例
    print_section("6. 多轮对话示例")

    # 添加助手回复到历史
    messages.append({
        "role": "assistant",
        "content": str(result) if 'result' in locals() else "抱歉，我遇到了一些问题。"
    })

    # 添加新用户消息
    messages.append({
        "role": "user",
        "content": "你能做什么？"
    })

    print("对话历史:")
    for i, msg in enumerate(messages):
        print(f"  {i+1}. {msg['role']}: {msg['content'][:50]}...")

    print("\n🤖 智能体正在思考...")
    try:
        result2 = agent.invoke({"messages": messages})
        print("\n✅ 智能体响应:")
        print(f"  {result2}")
    except Exception as e:
        print(f"❌ 调用失败: {e}")

    # 7. 总结
    print_section("7. 总结")
    print("✅ 示例 01 完成!")
    print("\n关键学习点:")
    print("  1. 使用 create_deep_agent() 创建基本智能体")
    print("  2. 系统提示词定义智能体行为")
    print("  3. 消息列表格式: role + content")
    print("  4. invoke() 方法执行对话")
    print("  5. 可以进行多轮对话")


if __name__ == "__main__":
    main()
