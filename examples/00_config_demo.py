#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置演示 - 展示如何使用自定义 OpenAI API 配置

本示例演示如何使用环境变量配置 OpenAI 客户端，包括自定义 base_url。
"""

from utils.config import (
    get_openai_client,
    get_base_url,
    get_model_name,
    get_temperature,
    get_max_tokens,
    print_header,
    print_section,
)


def main():
    """主函数 - 演示配置读取"""

    print_header("DeepAgents 配置演示")

    # 1. 显示当前配置
    print_section("1. 当前 OpenAI 配置")

    print(f"📡 API 基础 URL: {get_base_url()}")
    print(f"🤖 模型名称: {get_model_name()}")
    print(f"🌡️ 温度参数: {get_temperature()}")
    print(f"📊 最大 Token 数: {get_max_tokens()}")

    # 2. 创建客户端
    print_section("2. 客户端初始化")

    try:
        client = get_openai_client()
        print("✅ OpenAI 客户端创建成功")
        print(f"   客户端类型: {type(client).__name__}")
        print(f"   基础 URL: {client.base_url}")

        # 3. 测试连接
        print_section("3. 连接测试")

        # 注意：这里只是一个简单的配置演示
        # 实际的 API 调用需要有效的 API key
        print("ℹ️  注意: 这只是配置演示，实际 API 调用需要有效的 API key")
        print("    你可以使用以下方式测试连接:")
        print("    response = client.chat.completions.create(")
        print("        model='gpt-3.5-turbo',")
        print("        messages=[{'role': 'user', 'content': 'Hello!'}]")
        print("    )")

    except Exception as e:
        print(f"❌ 客户端创建失败: {e}")
        print("\n请检查:")
        print("1. 是否在 .env 文件中配置了 OPENAI_API_KEY")
        print("2. API key 是否有效")
        print("3. base_url 是否正确 (如果不使用默认)")

    # 4. 使用场景
    print_section("4. 使用场景示例")

    print("\n📝 常见的使用场景:")
    print("\n1️⃣ 默认 OpenAI API:")
    print("   # .env 文件不需要配置 base_url (使用默认值)")
    print("   OPENAI_API_KEY=your_key_here")
    print("   OPENAI_MODEL=gpt-4o-mini")

    print("\n2️⃣ Azure OpenAI:")
    print("   OPENAI_API_KEY=your_azure_key_here")
    print("   OPENAI_BASE_URL=https://your-resource.openai.azure.com/")
    print("   OPENAI_MODEL=gpt-4o")

    print("\n3️⃣ OpenRouter:")
    print("   OPENAI_API_KEY=sk-or-v1-...")
    print("   OPENAI_BASE_URL=https://openrouter.ai/api/v1/")
    print("   OPENAI_MODEL=openai/gpt-4o")

    print("\n4️⃣ 本地部署:")
    print("   OPENAI_API_KEY=local_key")
    print("   OPENAI_BASE_URL=http://localhost:8080/v1/")
    print("   OPENAI_MODEL=local-model")

    # 5. 总结
    print_section("5. 总结")
    print("✅ 配置演示完成!")
    print("\n💡 提示:")
    print("  • 使用自定义 API 时，请确保模型名称与平台兼容")
    print("  • 某些平台可能需要特定的认证方式")
    print("  • 查看平台文档获取正确的模型名称和配置")


if __name__ == "__main__":
    main()
