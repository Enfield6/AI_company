#!/usr/bin/env python3
"""
测试星火知识库API功能
"""

import os
import sys

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from AI_API.ai_the_second_edtion.knowledge_base_api import KnowledgeBaseAPI, use_knowledge_base_upload, \
    chat_with_knowledge_base


def test_knowledge_base_api():
    """测试知识库API功能"""
    print("=== 测试星火知识库API功能 ===")

    # API配置
    appid = "02aebe28"
    api_key = "1b7be35b6ed9f41af962133cdd917f52"
    api_secret = "MDY2ZTQ5MGY4YTBlNGRkOWFjZjY1MGM2"
    kb_id = "test_kb_001"

    # 创建知识库API对象
    kb_api = KnowledgeBaseAPI(appid, api_key, api_secret)

    # 测试创建知识库
    print("1. 测试创建知识库...")
    try:
        success = kb_api.create_knowledge_base(kb_id)
        if success:
            print("✅ 知识库创建成功")
        else:
            print("❌ 知识库创建失败")
    except Exception as e:
        print(f"❌ 创建知识库异常: {e}")

    # 测试上传文件
    print("\n2. 测试上传文件...")
    test_file_path = "test_document.txt"
    try:
        # 创建测试文件
        with open(test_file_path, "w", encoding="utf-8") as f:
            f.write("这是一个测试文档，用于验证知识库API功能。\n包含一些中文内容。")

        # 上传文件
        file_id = kb_api.upload_file(test_file_path, kb_id)
        print(f"✅ 文件上传成功，file_id: {file_id}")

        # 测试知识库对话
        print("\n3. 测试知识库对话...")
        question = "请总结一下这个文档的主要内容"
        response = kb_api.chat_with_knowledge_base(question, kb_id)
        print(f"✅ 知识库对话成功")
        print(f"问题: {question}")
        print(f"回答: {response[:200]}...")

    except Exception as e:
        print(f"❌ 文件上传或对话异常: {e}")
    finally:
        # 清理测试文件
        if os.path.exists(test_file_path):
            os.remove(test_file_path)


def test_utility_functions():
    """测试工具函数"""
    print("\n=== 测试工具函数 ===")

    # 测试文件上传工具函数
    print("1. 测试文件上传工具函数...")
    test_file_path = "test_utility.txt"
    try:
        # 创建测试文件
        with open(test_file_path, "w", encoding="utf-8") as f:
            f.write("这是工具函数测试文档。")

        # 使用工具函数上传
        file_id = use_knowledge_base_upload(test_file_path)
        print(f"✅ 工具函数上传成功，file_id: {file_id}")

    except Exception as e:
        print(f"❌ 工具函数上传异常: {e}")
    finally:
        # 清理测试文件
        if os.path.exists(test_file_path):
            os.remove(test_file_path)

    # 测试对话工具函数
    print("\n2. 测试对话工具函数...")
    try:
        response = chat_with_knowledge_base("你好，请介绍一下你自己", "test_kb_001")
        print(f"✅ 对话工具函数成功")
        print(f"回答: {response[:100]}...")
    except Exception as e:
        print(f"❌ 对话工具函数异常: {e}")


def main():
    """主测试函数"""
    print("开始测试星火知识库API...")
    print("=" * 50)

    # 测试知识库API
    test_knowledge_base_api()

    # 测试工具函数
    test_utility_functions()

    print("\n" + "=" * 50)
    print("测试完成！")


if __name__ == "__main__":
    main()
