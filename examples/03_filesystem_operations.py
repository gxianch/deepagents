#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
示例 03: 文件系统操作

本示例演示如何使用 FilesystemMiddleware 来让智能体具备文件系统操作能力。

学习目标:
- 理解 FilesystemMiddleware 的作用
- 掌握文件系统的基本操作：列出、读取、写入、编辑
- 学习文件权限和路径管理
- 了解文件系统工具的自动调用机制

核心概念:
1. FilesystemMiddleware - 提供文件系统操作能力的中间件
2. 工具函数:
   - ls: 列出文件和目录
   - read_file: 读取文件内容
   - write_file: 写入新文件
   - edit_file: 编辑现有文件
   - mkdir: 创建目录
   - rm: 删除文件或目录
3. 路径处理 - 相对路径和绝对路径
4. 文件编码 - UTF-8 编码处理

本示例创建一个文件助手，能够管理项目文件、执行文档操作等。
"""

import os
import tempfile
from deepagents import create_deep_agent
from deepagents.middleware.filesystem import FilesystemMiddleware
from utils.config import (
    print_header,
    print_section,
    ensure_api_key,
    get_model_name,
    create_output_dir,
)


def main():
    """主函数 - 演示文件系统操作"""

    print_header("DeepAgents 示例 03: 文件系统操作")

    # 1. 验证环境
    print_section("1. 验证环境配置")
    ensure_api_key()
    print("✅ 环境配置验证通过")

    # 2. 创建工作目录
    print_section("2. 准备工作环境")

    # 创建示例工作目录
    work_dir = create_output_dir("deepagents_examples")
    examples_dir = os.path.join(work_dir, "file_examples")

    print(f"工作目录: {work_dir}")
    print(f"示例目录: {examples_dir}")

    # 创建示例目录
    os.makedirs(examples_dir, exist_ok=True)

    # 创建一些示例文件
    sample_files = {
        "README.md": "# DeepAgents 文件系统示例\n\n这是一个测试文件。",
        "notes.txt": "学习笔记:\n1. 智能体很强大\n2. 工具很重要\n3. 文件系统操作很实用",
        "config.json": '{"name": "example", "version": "1.0", "debug": true}',
        "data.csv": "姓名,年龄,城市\n张三,25,北京\n李四,30,上海\n王五,28,广州",
    }

    for filename, content in sample_files.items():
        filepath = os.path.join(examples_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    print(f"✅ 已创建 {len(sample_files)} 个示例文件")

    # 3. 创建文件系统中间件
    print_section("3. 配置文件系统中间件")

    # 限制文件系统操作在示例目录内
    filesystem_middleware = FilesystemMiddleware(
        base_path=examples_dir,
        allow_exec=False,  # 不允许执行命令
        max_file_size=1024 * 1024,  # 1MB 最大文件大小
    )

    print("✅ 文件系统中间件已配置")
    print(f"  基础路径: {examples_dir}")
    print(f"  允许执行: False")
    print(f"  最大文件: 1MB")

    # 4. 定义系统提示词
    print_section("4. 配置系统提示词")

    system_prompt = f"""你是一个文件助手，专门帮助用户管理文件。

你的能力:
1. 列出目录内容 (ls)
2. 读取文件内容 (read_file)
3. 创建新文件 (write_file)
4. 编辑现有文件 (edit_file)
5. 创建目录 (mkdir)
6. 删除文件或目录 (rm)

请注意:
- 你只能在 {examples_dir} 目录内操作
- 不要执行任何程序或命令
- 保持文件编码为 UTF-8
- 对于敏感文件要谨慎操作

请友好地帮助用户，用中文交流。"""

    print("✅ 系统提示词已配置")

    # 5. 创建智能体
    print_section("5. 创建智能体")

    agent = create_deep_agent(
        model=get_model_name(),
        middleware=[filesystem_middleware],
        system_prompt=system_prompt,
        name="file_assistant",
    )

    print("✅ 文件助手智能体创建成功")

    # 6. 测试场景 1: 列出文件
    print_section("6. 场景 1: 列出目录内容")

    messages = [{
        "role": "user",
        "content": "请列出当前目录的所有文件"
    }]

    print("用户请求:", messages[0]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 智能体响应:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 7. 测试场景 2: 读取文件
    print_section("7. 场景 2: 读取文件内容")

    messages.append({
        "role": "user",
        "content": "请读取 notes.txt 文件的内容"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 智能体响应:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 8. 测试场景 3: 创建文件
    print_section("8. 场景 3: 创建新文件")

    messages.append({
        "role": "user",
        "content": "创建一个新文件叫 'todo.md'，内容是我的学习计划"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 智能体响应:")
        print(f"  {result}")

        # 检查文件是否真的创建了
        todo_path = os.path.join(examples_dir, "todo.md")
        if os.path.exists(todo_path):
            print("\n📝 文件已创建，内容:")
            with open(todo_path, 'r', encoding='utf-8') as f:
                print(f.read())
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 9. 测试场景 4: 编辑文件
    print_section("9. 场景 4: 编辑现有文件")

    messages.append({
        "role": "user",
        "content": "在 README.md 文件末尾添加一行: '更新时间: 2024-01-08'"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 智能体响应:")
        print(f"  {result}")

        # 检查文件是否被修改
        readme_path = os.path.join(examples_dir, "README.md")
        if os.path.exists(readme_path):
            print("\n📝 README.md 更新后内容:")
            with open(readme_path, 'r', encoding='utf-8') as f:
                print(f.read())
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 10. 总结
    print_section("10. 总结")
    print("✅ 示例 03 完成!")
    print("\n关键学习点:")
    print("  1. FilesystemMiddleware 让智能体具备文件系统操作能力")
    print("  2. 可以限制智能体的操作范围和权限")
    print("  3. 支持常见的文件操作：列出、读取、写入、编辑")
    print("  4. 智能体会自动调用合适的工具函数")
    print("  5. 路径处理需要注意安全性和权限控制")
    print("\n💡 提示: 文件系统操作是构建文档助手、代码助手等的重要基础!")


if __name__ == "__main__":
    main()
