# OpenAI Base URL 配置更新

## 📝 更新概述

**日期**: 2026-01-08
**更新**: 添加 OpenAI 自定义 base_url 支持

## ✅ 完成的工作

### 1. 环境变量配置

#### 更新 `.env.example`
添加了 `OPENAI_BASE_URL` 配置项：

```bash
# 可选：自定义 API 基础 URL (默认: https://api.openai.com/v1)
# 用于使用自定义的 OpenAI 兼容端点，如:
# - Azure OpenAI: https://your-resource.openai.azure.com/
# - OpenRouter: https://openrouter.ai/api/v1/
# - 本地部署: http://localhost:8080/v1/
OPENAI_BASE_URL=https://api.openai.com/v1
```

### 2. 工具函数更新

#### 更新 `utils/config.py`
- ✅ 添加 `get_base_url()` 函数
- ✅ 更新 `get_openai_client()` 支持 base_url 参数
- ✅ 更新 `__all__` 导出列表

**新增功能**:
```python
def get_base_url() -> str:
    """获取 OpenAI API 基础 URL"""
    return os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
```

**更新功能**:
```python
def get_openai_client() -> OpenAI:
    api_key = ensure_api_key()
    base_url = get_base_url()

    return OpenAI(
        api_key=api_key,
        base_url=base_url,  # 新增：支持自定义 base_url
        timeout=60.0,
        max_retries=3,
    )
```

#### 更新 `utils/__init__.py`
- ✅ 添加 `get_base_url` 到导出列表

### 3. 文档更新

#### 更新 `README.md`
- ✅ 在环境变量表格中添加 `OPENAI_BASE_URL` 说明
- ✅ 添加"支持的 API 提供商"章节
- ✅ 提供多种 API 提供商的配置示例
- ✅ 在工具模块部分添加 `get_base_url` 说明
- ✅ 添加配置演示章节

### 4. 新增配置演示

#### 创建 `00_config_demo.py`
创建了配置演示脚本，展示：
- 当前配置读取
- 客户端初始化
- 连接测试方法
- 常见使用场景
- 各种 API 提供商的配置示例

## 🔧 支持的 API 提供商

### 1. 默认 OpenAI
```bash
OPENAI_API_KEY=sk-...
OPENAI_BASE_URL=https://api.openai.com/v1
```

### 2. Azure OpenAI
```bash
OPENAI_API_KEY=your_azure_key
OPENAI_BASE_URL=https://your-resource.openai.azure.com/
```

### 3. OpenRouter
```bash
OPENAI_API_KEY=sk-or-v1-...
OPENAI_BASE_URL=https://openrouter.ai/api/v1/
```

### 4. 本地部署
```bash
OPENAI_API_KEY=local_key
OPENAI_BASE_URL=http://localhost:8080/v1/
```

## 🚀 使用方法

### 查看当前配置
```bash
python 00_config_demo.py
```

### 配置自定义 API
1. 复制 `.env.example` 为 `.env`
2. 编辑 `.env` 文件，设置 `OPENAI_BASE_URL`
3. 设置对应的 `OPENAI_API_KEY`
4. 运行示例

### 示例配置
```bash
# Azure OpenAI 示例
cp .env.example .env

# 编辑 .env 文件
OPENAI_API_KEY=your_azure_key_here
OPENAI_BASE_URL=https://your-resource.openai.azure.com/
OPENAI_MODEL=gpt-4o

# 运行示例
python 01_basic_agent.py
```

## 📊 更新统计

| 项目 | 状态 |
|------|------|
| 环境变量配置 | ✅ 完成 |
| 工具函数更新 | ✅ 完成 |
| 文档更新 | ✅ 完成 |
| 配置演示 | ✅ 完成 |
| 验证测试 | ✅ 通过 |

## 💡 使用建议

1. **默认值**: 如果不设置 `OPENAI_BASE_URL`，将使用默认的 OpenAI API
2. **兼容性**: 确保使用的模型名称与 API 提供商兼容
3. **认证**: 某些提供商可能需要特定的认证方式
4. **模型名称**: 不同平台的模型名称可能不同

## 🔍 验证结果

✅ 所有 Python 文件语法正确
✅ 项目结构完整
✅ 配置文件更新正确
✅ 文档说明完整
✅ 验证测试通过

## 🎉 更新完成

OpenAI base_url 配置功能已成功添加！现在你可以使用多种 OpenAI 兼容的 API 提供商，包括：

- ✅ 默认 OpenAI API
- ✅ Azure OpenAI
- ✅ OpenRouter
- ✅ 本地部署的 API

---
**状态**: ✅ 完成
**验证**: ✅ 通过
**可用**: ✅ 是
