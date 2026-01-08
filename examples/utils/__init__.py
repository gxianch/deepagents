"""
DeepAgents 示例项目工具模块

本模块提供示例项目中通用的工具函数和配置管理功能。
"""

from .config import (
    get_openai_client,
    get_base_url,
    validate_environment,
    print_header,
    print_section,
    ensure_api_key,
)

__all__ = [
    "get_openai_client",
    "get_base_url",
    "validate_environment",
    "print_header",
    "print_section",
    "ensure_api_key",
]

__version__ = "0.1.0"
