"""
配置管理和通用工具函数

提供 OpenAI 客户端初始化、环境验证、输出格式化等功能。
"""

import os
import sys
from typing import Optional
from openai import OpenAI
from dotenv import load_dotenv


def load_environment() -> None:
    """加载环境变量"""
    # 尝试加载 .env 文件
    load_dotenv()


def validate_environment() -> bool:
    """验证环境配置是否正确"""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ 错误：未找到 OPENAI_API_KEY 环境变量")
        print("\n请按以下步骤配置：")
        print("1. 复制 .env.example 为 .env")
        print("2. 在 .env 文件中填入你的 OpenAI API Key")
        print("3. 或者直接设置环境变量：")
        print("   export OPENAI_API_KEY=your_api_key_here")
        return False
    return True


def ensure_api_key() -> str:
    """确保 API key 可用，否则退出"""
    if not validate_environment():
        sys.exit(1)
    return os.getenv("OPENAI_API_KEY", "")


def get_base_url() -> str:
    """获取 OpenAI API 基础 URL"""
    return os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")


def get_openai_client() -> OpenAI:
    """
    获取 OpenAI 客户端实例

    Returns:
        OpenAI: 配置好的 OpenAI 客户端

    Raises:
        ValueError: 当未找到 API key 时
    """
    api_key = ensure_api_key()
    base_url = get_base_url()

    return OpenAI(
        api_key=api_key,
        base_url=base_url,
        timeout=60.0,
        max_retries=3,
    )


def get_model_name() -> str:
    """获取要使用的模型名称"""
    return os.getenv("OPENAI_MODEL", "gpt-4o-mini")


def get_temperature() -> float:
    """获取温度参数"""
    temp_str = os.getenv("OPENAI_TEMPERATURE", "0.7")
    try:
        return float(temp_str)
    except ValueError:
        return 0.7


def get_max_tokens() -> int:
    """获取最大 token 数"""
    max_tokens_str = os.getenv("OPENAI_MAX_TOKENS", "1000")
    try:
        return int(max_tokens_str)
    except ValueError:
        return 1000


def print_header(title: str, width: int = 60) -> None:
    """
    打印格式化的标题

    Args:
        title: 标题文本
        width: 总宽度
    """
    print("\n" + "=" * width)
    print(f" {title} ".center(width))
    print("=" * width)


def print_section(title: str, width: int = 60) -> None:
    """
    打印格式化的章节标题

    Args:
        title: 章节标题
        width: 总宽度
    """
    print("\n" + "-" * width)
    print(f" {title} ".center(width))
    print("-" * width)


def print_result(result: dict, title: str = "结果") -> None:
    """
    打印格式化的结果

    Args:
        result: 要打印的结果字典
        title: 结果标题
    """
    print_section(title)
    for key, value in result.items():
        if isinstance(value, dict):
            print(f"\n📌 {key}:")
            for sub_key, sub_value in value.items():
                print(f"   • {sub_key}: {sub_value}")
        else:
            print(f"📌 {key}: {value}")
    print()


def safe_execute(func, *args, **kwargs):
    """
    安全执行函数，处理异常

    Args:
        func: 要执行的函数
        *args: 位置参数
        **kwargs: 关键字参数

    Returns:
        函数执行结果或 None（如果出错）
    """
    try:
        return func(*args, **kwargs)
    except Exception as e:
        print(f"❌ 执行错误: {e}")
        print(f"错误类型: {type(e).__name__}")
        return None


def format_tool_result(result) -> str:
    """
    格式化工具调用结果

    Args:
        result: 工具调用结果

    Returns:
        格式化后的字符串
    """
    if isinstance(result, dict):
        return "\n".join([f"  • {k}: {v}" for k, v in result.items()])
    return str(result)


def create_output_dir(dir_name: str = "output") -> str:
    """
    创建输出目录

    Args:
        dir_name: 目录名称

    Returns:
        目录路径
    """
    output_dir = os.path.join(os.getcwd(), dir_name)
    os.makedirs(output_dir, exist_ok=True)
    return output_dir


# 初始化环境
load_environment()

# 导出便捷函数
__all__ = [
    "load_environment",
    "validate_environment",
    "ensure_api_key",
    "get_openai_client",
    "get_base_url",
    "get_model_name",
    "get_temperature",
    "get_max_tokens",
    "print_header",
    "print_section",
    "print_result",
    "safe_execute",
    "format_tool_result",
    "create_output_dir",
]
