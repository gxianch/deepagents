#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
项目结构验证脚本

用于检查 deepagents-examples 项目的完整性和文件结构。
"""

import os
import sys
from pathlib import Path


def check_file_exists(file_path: str, description: str) -> bool:
    """检查文件是否存在"""
    if os.path.exists(file_path):
        size = os.path.getsize(file_path)
        print(f"✅ {description}: {file_path} ({size:,} bytes)")
        return True
    else:
        print(f"❌ {description}: {file_path} (未找到)")
        return False


def main():
    """主函数"""
    print("=" * 70)
    print("DeepAgents Examples 项目验证")
    print("=" * 70)

    # 检查项目根目录
    project_root = Path(__file__).parent
    print(f"\n📁 项目根目录: {project_root}")

    # 必需文件列表
    required_files = [
        ("README.md", "项目说明文档"),
        ("pyproject.toml", "项目配置文件"),
        (".env.example", "环境变量模板"),
        ("verify_project.py", "验证脚本"),
    ]

    # 示例文件列表
    example_files = [
        ("01_basic_agent.py", "示例 1: 基本智能体"),
        ("02_tool_calling.py", "示例 2: 工具调用"),
        ("03_filesystem_operations.py", "示例 3: 文件系统操作"),
        ("04_math_assistant.py", "示例 4: 数学助手"),
        ("05_file_search_grep.py", "示例 5: 文件搜索"),
        ("06_task_planning.py", "示例 6: 任务规划"),
        ("07_subagents_basic.py", "示例 7: 子智能体"),
        ("08_parallel_subagents.py", "示例 8: 并行子智能体"),
        ("09_research_assistant.py", "示例 9: 研究助手"),
        ("10_data_pipeline_automation.py", "示例 10: 数据流水线"),
    ]

    # Utils 文件列表
    utils_files = [
        ("utils/__init__.py", "Utils 模块"),
        ("utils/config.py", "配置工具"),
    ]

    all_passed = True

    # 检查必需文件
    print("\n" + "=" * 70)
    print("检查必需文件")
    print("=" * 70)
    for filename, description in required_files:
        if not check_file_exists(project_root / filename, description):
            all_passed = False

    # 检查示例文件
    print("\n" + "=" * 70)
    print("检查示例文件")
    print("=" * 70)
    for filename, description in example_files:
        if not check_file_exists(project_root / filename, description):
            all_passed = False

    # 检查 utils 文件
    print("\n" + "=" * 70)
    print("检查 Utils 文件")
    print("=" * 70)
    for filename, description in utils_files:
        if not check_file_exists(project_root / filename, description):
            all_passed = False

    # 统计信息
    print("\n" + "=" * 70)
    print("项目统计")
    print("=" * 70)

    total_files = len(required_files) + len(example_files) + len(utils_files)
    print(f"总文件数: {total_files}")

    # 检查 Python 语法
    print("\n" + "=" * 70)
    print("Python 语法检查")
    print("=" * 70)

    python_files = [f for f, _ in example_files + utils_files if f.endswith('.py')]

    for py_file in python_files:
        file_path = project_root / py_file
        if file_path.exists():
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    compile(content, file_path, 'exec')
                print(f"✅ {py_file}: 语法正确")
            except SyntaxError as e:
                print(f"❌ {py_file}: 语法错误 - {e}")
                all_passed = False

    # 检查 README
    print("\n" + "=" * 70)
    print("README 检查")
    print("=" * 70)

    readme_path = project_root / "README.md"
    if readme_path.exists():
        with open(readme_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 检查关键章节
        sections = [
            "项目简介",
            "快速开始",
            "示例列表",
            "使用指南",
        ]

        for section in sections:
            if section in content:
                print(f"✅ 包含章节: {section}")
            else:
                print(f"⚠️  缺少章节: {section}")

        print(f"\n📄 README 大小: {len(content):,} 字符")
        print(f"📄 README 行数: {content.count(chr(10)) + 1:,} 行")

    # 最终结果
    print("\n" + "=" * 70)
    print("验证结果")
    print("=" * 70)

    if all_passed:
        print("✅ 所有检查通过！项目结构完整。")
        print("\n🚀 你可以开始运行示例了:")
        print("   python 01_basic_agent.py")
        return 0
    else:
        print("❌ 某些检查失败，请修复后重试。")
        return 1


if __name__ == "__main__":
    sys.exit(main())
