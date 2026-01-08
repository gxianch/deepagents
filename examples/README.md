# DeepAgents 库基础开发示例

> 从入门到精通的 10 个实战示例，带你掌握深度智能体开发

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![DeepAgents](https://img.shields.io/badge/deepagents-库-orange.svg)](https://github.com/anthropics/deepagents)
[![OpenAI](https://img.shields.io/badge/openai-api-green.svg)](https://openai.com/api/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📚 项目简介

本项目提供了一套完整的 **DeepAgents** 库学习示例，从基础到高级，总共 10 个精心设计的 Python 示例。通过这些示例，你将学会如何使用 DeepAgents 构建各种类型的深度智能体应用。

**DeepAgents** 是一个基于 LangGraph 的高级智能体框架，支持任务规划、子智能体协作、文件系统操作等强大功能。

## 🎯 学习目标

完成本项目学习后，你将能够：

- ✅ 熟练使用 `create_deep_agent()` 创建各种智能体
- ✅ 设计和实现自定义工具函数
- ✅ 掌握文件系统中间件的使用
- ✅ 构建子智能体系统
- ✅ 实现并行任务处理
- ✅ 开发生产级的智能体应用

## 📋 示例列表

### 🔰 基础级别 (5个示例)

| 示例 | 文件名 | 描述 | 核心概念 |
|------|--------|------|----------|
| 1 | [01_basic_agent.py](./01_basic_agent.py) | 第一个智能体 - 基本对话 | create_deep_agent、消息处理 |
| 2 | [02_tool_calling.py](./02_tool_calling.py) | 工具调用基础 | 工具定义、参数传递 |
| 3 | [03_filesystem_operations.py](./03_filesystem_operations.py) | 文件系统操作 | FilesystemMiddleware、文件读写 |
| 4 | [04_math_assistant.py](./04_math_assistant.py) | 简单助手应用 | 多工具协作、结果持久化 |
| 5 | [05_file_search_grep.py](./05_file_search_grep.py) | 文件搜索和文本处理 | grep 搜索、glob 模式匹配 |

### 🔱 中级级别 (3个示例)

| 示例 | 文件名 | 描述 | 核心概念 |
|------|--------|------|----------|
| 6 | [06_task_planning.py](./06_task_planning.py) | 任务规划和管理 | TodoListMiddleware、任务分解 |
| 7 | [07_subagents_basic.py](./07_subagents_basic.py) | 子智能体基础 | SubAgent、任务委派 |
| 8 | [08_parallel_subagents.py](./08_parallel_subagents.py) | 并行子智能体 | 并发执行、结果聚合 |

### 🚀 高级级别 (2个示例)

| 示例 | 文件名 | 描述 | 核心概念 |
|------|--------|------|----------|
| 9 | [09_research_assistant.py](./09_research_assistant.py) | 研究助手应用 | 完整工作流、系统架构 |
| 10 | [10_data_pipeline_automation.py](./10_data_pipeline_automation.py) | 数据处理管道 | 自动化流水线、错误处理 |

## 🚀 快速开始

### 环境要求

- Python 3.11 或更高版本
- OpenAI API Key
- uv 包管理器 (推荐) 或 pip

### 1. 克隆项目

```bash
git clone <repository-url>
cd deepagents-examples
```

### 2. 安装依赖

#### 使用 uv (推荐)

```bash
# 安装 uv (如果没有)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 创建虚拟环境并安装依赖
uv venv
source .venv/bin/activate  # Linux/Mac
# 或 .venv\Scripts\activate  # Windows

uv pip install -e .
```

#### 使用 pip

```bash
pip install -e .
```

### 3. 配置环境变量

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，填入你的 OpenAI API Key
OPENAI_API_KEY=your_openai_api_key_here
```

### 4. 运行示例

```bash
# 运行第一个示例
python 01_basic_agent.py

# 运行所有示例
for i in {01..10}; do
    echo "运行示例 $i..."
    python ${i}_*.py
done
```

## 📖 使用指南

### 基础示例运行指南

#### 示例 1: 基本对话

```bash
python 01_basic_agent.py
```

**学习要点:**
- 智能体的创建和调用
- 系统提示词的作用
- 消息格式和处理

#### 示例 2: 工具调用

```bash
python 02_tool_calling.py
```

**学习要点:**
- 工具函数定义
- 参数类型和验证
- 工具调用流程

#### 示例 3: 文件系统操作

```bash
python 03_filesystem_operations.py
```

**学习要点:**
- FilesystemMiddleware 配置
- 文件读写操作
- 权限和安全控制

### 中级示例运行指南

#### 示例 6: 任务规划

```bash
python 06_task_planning.py
```

**学习要点:**
- 复杂任务分解
- 优先级管理
- 动态计划调整

#### 示例 7: 子智能体

```bash
python 07_subagents_basic.py
```

**学习要点:**
- 子智能体定义和配置
- 任务委派机制
- 上下文隔离

#### 示例 8: 并行处理

```bash
python 08_parallel_subagents.py
```

**学习要点:**
- 并行任务调度
- 性能优化
- 结果聚合

### 高级示例运行指南

#### 示例 9: 研究助手

```bash
python 09_research_assistant.py
```

**特点:**
- 综合应用多种功能
- 完整的项目流程
- 实际应用场景

**运行时间:** 约 2-5 分钟

#### 示例 10: 数据流水线

```bash
python 10_data_pipeline_automation.py
```

**特点:**
- 企业级应用架构
- 自动化处理
- 监控和告警

**运行时间:** 约 3-5 分钟

## 📁 项目结构

```
deepagents-examples/
├── README.md                 # 项目说明文档
├── pyproject.toml           # uv 依赖配置
├── .env.example             # 环境变量模板
├── utils/                   # 工具模块
│   ├── __init__.py
│   └── config.py            # 配置和通用工具
├── 01_basic_agent.py        # 基础示例
├── 02_tool_calling.py
├── 03_filesystem_operations.py
├── 04_math_assistant.py
├── 05_file_search_grep.py
├── 06_task_planning.py
├── 07_subagents_basic.py
├── 08_parallel_subagents.py
├── 09_research_assistant.py
└── 10_data_pipeline_automation.py
```

## ⚙️ 配置说明

### 环境变量

| 变量名 | 必需 | 默认值 | 说明 |
|--------|------|--------|------|
| `OPENAI_API_KEY` | ✅ | - | OpenAI API 密钥 |
| `OPENAI_BASE_URL` | ❌ | https://api.openai.com/v1 | API 基础 URL，支持自定义端点 |
| `OPENAI_MODEL` | ❌ | gpt-4o-mini | 使用的模型 |
| `OPENAI_TEMPERATURE` | ❌ | 0.7 | 模型温度参数 |
| `OPENAI_MAX_TOKENS` | ❌ | 1000 | 最大 token 数 |

### 支持的 API 提供商

本项目支持多种 OpenAI 兼容的 API 提供商：

```bash
# 1. 默认 OpenAI
OPENAI_API_KEY=sk-...
OPENAI_BASE_URL=https://api.openai.com/v1

# 2. Azure OpenAI
OPENAI_API_KEY=your_azure_key
OPENAI_BASE_URL=https://your-resource.openai.azure.com/

# 3. OpenRouter
OPENAI_API_KEY=sk-or-v1-...
OPENAI_BASE_URL=https://openrouter.ai/api/v1/

# 4. 本地部署
OPENAI_API_KEY=local_key
OPENAI_BASE_URL=http://localhost:8080/v1/
```

### 模型选择

推荐模型列表：

| 模型 | 特点 | 适用场景 |
|------|------|----------|
| `gpt-4o-mini` | 快速、便宜 | 开发测试 |
| `gpt-4o` | 能力强 | 复杂任务 |
| `gpt-4-turbo` | 平衡性能 | 生产环境 |

## 🔧 工具模块

`utils/config.py` 提供以下功能：

```python
from utils.config import (
    get_openai_client,      # 获取 OpenAI 客户端
    get_base_url,           # 获取 API 基础 URL
    validate_environment,    # 验证环境配置
    print_header,           # 打印标题
    print_section,          # 打印章节
    ensure_api_key,         # 确保 API key 存在
)
```

### 配置演示

运行配置演示查看当前设置：

```bash
python 00_config_demo.py
```

## 🎓 学习路径

### 第1阶段: 基础掌握 (示例 1-5)

**目标:** 理解 DeepAgents 的基本概念

**建议:**
1. 逐个运行示例，观察输出
2. 修改示例参数，观察行为变化
3. 尝试添加自己的工具和功能

**时间安排:** 1-2 天

### 第2阶段: 进阶理解 (示例 6-8)

**目标:** 掌握复杂功能

**建议:**
1. 理解任务分解的逻辑
2. 实验不同的子智能体配置
3. 分析并行处理的性能提升

**时间安排:** 2-3 天

### 第3阶段: 实际应用 (示例 9-10)

**目标:** 构建真实应用

**建议:**
1. 深入分析系统架构
2. 根据需求修改和扩展
3. 构建自己的深度智能体项目

**时间安排:** 3-5 天

## 🛠️ 常见问题

### Q: 运行示例时出现 API Key 错误

**A:** 确保你已经：
1. 在 `.env` 文件中正确配置了 `OPENAI_API_KEY`
2. API Key 具有足够的余额
3. 网络连接正常

### Q: 子智能体相关示例运行失败

**A:** SubAgentMiddleware 的 API 可能会根据 deepagents 的实际实现有所调整。如果遇到问题，请参考最新的 deepagents 文档。

### Q: 如何自定义工具函数

**A:** 参考示例 2，自定义工具需要：
1. 定义函数
2. 在工具列表中声明
3. 指定参数类型和描述

### Q: 如何提高示例运行速度

**A:** 可以：
1. 使用更快的模型（如 gpt-4o-mini）
2. 减少并发数
3. 跳过可选的分析步骤

## 📝 注意事项

1. **API 使用成本**: 运行示例会消耗 OpenAI API token，请注意费用控制
2. **网络要求**: 部分示例需要稳定的网络连接
3. **Python 版本**: 必须使用 Python 3.11 或更高版本
4. **依赖更新**: 建议定期更新依赖包到最新版本

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

### 贡献方式

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

### 改进建议

- 添加新的示例
- 优化现有代码
- 改进文档
- 修复 Bug

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- [DeepAgents](https://github.com/anthropics/deepagents) - 强大的智能体框架
- [OpenAI](https://openai.com/) - 优秀的 AI 模型
- [LangChain](https://www.langchain.com/) - 基础组件库

## 📞 支持

如果你在使用过程中遇到问题，可以通过以下方式获得帮助：

- 提交 [Issue](../../issues)
- 查看 [DeepAgents 文档](https://github.com/anthropics/deepagents)
- 加入讨论群

## 🎉 开始你的 DeepAgents 之旅！

选择一个示例，开始你的学习之旅吧！

```bash
python 01_basic_agent.py
```

---

⭐ 如果这个项目对你有帮助，请给它一个星标！
