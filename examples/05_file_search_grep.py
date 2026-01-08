#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
示例 05: 文件搜索和文本处理

本示例演示如何使用高级文件系统工具进行文件搜索、文本搜索和内容处理。

学习目标:
- 掌握 grep 文本搜索工具的使用
- 学习 glob 模式匹配和文件发现
- 理解文件内容分析和提取
- 掌握文本处理和格式化输出

核心概念:
1. grep 工具 - 在文件中搜索文本模式
2. glob 工具 - 使用通配符匹配文件
3. 文件类型识别 - 自动识别不同文件格式
4. 文本分析 - 统计词频、查找关键词
5. 结果聚合 - 整合多个文件的搜索结果

本示例创建一个文本处理助手，能够:
- 在多个文件中搜索文本
- 按模式匹配文件
- 分析文件内容
- 生成搜索报告
"""

import os
import re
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


def main():
    """主函数 - 演示文件搜索和文本处理"""

    print_header("DeepAgents 示例 05: 文件搜索和文本处理")

    # 1. 验证环境
    print_section("1. 验证环境配置")
    ensure_api_key()
    print("✅ 环境配置验证通过")

    # 2. 创建测试环境
    print_section("2. 创建测试环境")

    output_dir = create_output_dir("search_examples")
    docs_dir = os.path.join(output_dir, "documents")
    code_dir = os.path.join(output_dir, "code_samples")

    os.makedirs(docs_dir, exist_ok=True)
    os.makedirs(code_dir, exist_ok=True)

    print(f"输出目录: {output_dir}")
    print(f"文档目录: {docs_dir}")
    print(f"代码目录: {code_dir}")

    # 创建测试文档
    test_docs = {
        "project_plan.md": """# 项目计划

## 阶段 1: 需求分析
- 收集用户需求
- 分析业务流程
- 定义系统边界

## 阶段 2: 设计
- 架构设计
- 数据库设计
- 接口设计

## 阶段 3: 开发
- 前端开发
- 后端开发
- 测试

## 阶段 4: 部署
- 环境配置
- 上线部署
- 监控维护

负责人: 张三
截止日期: 2024-06-30
""",
        "meeting_notes.txt": """会议记录 - 2024-01-08

参与人员: 张三, 李四, 王五

议题:
1. 项目进度汇报
   - 需求分析已完成
   - 设计阶段进行中
   - 预计下周开始开发

2. 技术选型讨论
   - 前端: React
   - 后端: Python + FastAPI
   - 数据库: PostgreSQL
   - 部署: Docker + Kubernetes

3. 下一步计划
   - 完成架构设计评审
   - 启动开发环境搭建
   - 制定详细开发计划

待办事项:
- [ ] 李四: 完成数据库设计
- [ ] 王五: 准备开发环境
- [ ] 张三: 整理技术方案

下次会议: 2024-01-15
""",
        "requirements.txt": """# 项目依赖

# 核心框架
fastapi==0.104.1
uvicorn==0.24.0

# 数据库
sqlalchemy==2.0.23
psycopg2-binary==2.9.9

# 认证
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4

# 其他工具
python-dotenv==1.0.0
requests==2.31.0
""",
        "readme.md": """# 项目 README

欢迎使用我们的项目！

## 快速开始

1. 克隆仓库
2. 安装依赖: `pip install -r requirements.txt`
3. 运行应用: `python main.py`

## 功能特性

- 用户认证
- 数据管理
- API 接口
- 文档生成

## 联系方式

邮箱: contact@example.com
""",
        "sample.py": """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
\"\"\"
示例 Python 脚本
\"\"\"

import os
import sys
from typing import List, Dict

def main():
    \"\"\"主函数\"\"\"
    print("Hello, World!")
    return 0

if __name__ == "__main__":
    sys.exit(main())
""",
        "config.json": """{
  "database": {
    "host": "localhost",
    "port": 5432,
    "name": "myproject",
    "user": "admin",
    "password": "secret"
  },
  "api": {
    "version": "v1",
    "debug": true,
    "timeout": 30
  },
  "logging": {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
  }
}"""
    }

    for filename, content in test_docs.items():
        if filename.endswith('.py'):
            filepath = os.path.join(code_dir, filename)
        else:
            filepath = os.path.join(docs_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    print(f"✅ 已创建 {len(test_docs)} 个测试文件")

    # 3. 定义搜索工具
    print_section("3. 定义搜索工具")

    # 实际项目中，这些工具通常已经在 FilesystemMiddleware 中可用
    # 这里只是为了演示如何定义自定义搜索工具
    search_tools = [
        {
            "name": "text_searcher",
            "description": "在文件中搜索文本内容",
            "parameters": {
                "type": "object",
                "properties": {
                    "search_term": {
                        "type": "string",
                        "description": "要搜索的文本或正则表达式"
                    },
                    "file_pattern": {
                        "type": "string",
                        "description": "文件匹配模式，如 '*.md' 或 '*.txt'"
                    }
                },
                "required": ["search_term"]
            }
        },
        {
            "name": "file_analyzer",
            "description": "分析文件内容统计信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_pattern": {
                        "type": "string",
                        "description": "要分析的文件模式"
                    }
                },
                "required": ["file_pattern"]
            }
        }
    ]

    print("可用搜索工具:")
    for tool in search_tools:
        print(f"  • {tool['name']}: {tool['description']}")

    # 4. 创建文件系统中间件
    print_section("4. 配置文件系统中间件")

    filesystem_middleware = FilesystemMiddleware(
        base_path=output_dir,
        allow_exec=False,
    )

    # 5. 定义系统提示词
    print_section("5. 配置系统提示词")

    system_prompt = f"""你是一个专业的文档搜索和文本处理助手。

你的能力:
1. 在文件中搜索特定文本 (grep)
2. 按模式匹配文件 (glob)
3. 分析文件内容和统计信息
4. 生成搜索报告

可用工具:
- ls: 列出文件
- grep: 搜索文件内容
- glob: 文件模式匹配
- read_file: 读取文件
- write_file: 写入文件

搜索技巧:
- 使用精确的关键词
- 利用文件类型筛选
- 分析搜索结果
- 生成有用的报告

请:
- 仔细分析搜索结果
- 提供详细的统计信息
- 生成易读的报告文件
- 用中文友好交流

搜索范围: {output_dir}"""

    print("✅ 系统提示词已配置")

    # 6. 创建智能体
    print_section("6. 创建搜索助手智能体")

    agent = create_deep_agent(
        model=get_model_name(),
        middleware=[filesystem_middleware],
        system_prompt=system_prompt,
        name="search_assistant",
    )

    print("✅ 搜索助手智能体创建成功")

    # 7. 测试场景 1: 搜索关键词
    print_section("7. 场景 1: 搜索关键词")

    messages = [{
        "role": "user",
        "content": "在所有文件中搜索 '项目' 这个关键词，并统计出现次数"
    }]

    print("用户请求:", messages[0]['content'])
    print("\n🤖 智能体正在搜索...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 搜索结果:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 8. 测试场景 2: 按文件类型搜索
    print_section("8. 场景 2: 按文件类型搜索")

    messages.append({
        "role": "user",
        "content": "在所有的 .md 文件中搜索 '计划' 或 '阶段' 相关的词"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在搜索...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 搜索结果:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 9. 测试场景 3: 搜索配置信息
    print_section("9. 场景 3: 搜索配置信息")

    messages.append({
        "role": "user",
        "content": "搜索所有文件中的配置信息，包括数据库连接、端口号、API 版本等"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在搜索...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 搜索结果:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 10. 测试场景 4: 代码分析
    print_section("10. 场景 4: 代码文件分析")

    messages.append({
        "role": "user",
        "content": "分析所有的 Python 文件，列出导入的模块和定义的函数"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在分析...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 分析结果:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 11. 测试场景 5: 生成搜索报告
    print_section("11. 场景 5: 生成综合搜索报告")

    messages.append({
        "role": "user",
        "content": "请生成一份综合搜索报告，包括：1) 所有文件的基本信息 2) 关键词统计 3) 文件类型分布 4) 推荐的后续分析"
    })

    print("用户请求:", messages[-1]['content'])
    print("\n🤖 智能体正在生成报告...")

    try:
        result = agent.invoke({"messages": messages})
        print("\n✅ 报告生成完成:")
        print(f"  {result}")
    except Exception as e:
        print(f"❌ 错误: {e}")

    # 12. 检查生成的报告
    print_section("12. 检查生成的报告")

    for root, dirs, files in os.walk(output_dir):
        for file in files:
            if file.endswith('.md') or file.endswith('.txt'):
                filepath = os.path.join(root, file)
                rel_path = os.path.relpath(filepath, output_dir)
                print(f"\n📄 {rel_path}:")
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if len(content) > 300:
                            print(content[:300] + "...")
                        else:
                            print(content)
                except Exception as e:
                    print(f"读取错误: {e}")

    # 13. 总结
    print_section("13. 总结")
    print("✅ 示例 05 完成!")
    print("\n关键学习点:")
    print("  1. grep 工具强大的文本搜索能力")
    print("  2. glob 模式匹配可以快速发现文件")
    print("  3. 文件内容分析需要多种技巧结合")
    print("  4. 搜索结果需要合理组织和展示")
    print("  5. 文本处理是信息检索的重要基础")
    print("\n💡 提示: 尝试组合更多搜索条件和模式!")
