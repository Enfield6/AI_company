#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys

sys.path.append('.')

from AI_API.ai_the_second_edtion.RAG_upload import use_upload


def test_file_upload():
    """测试文件上传功能"""
    print("=== 文件上传测试 ===")

    # 测试文件路径
    test_file = "AI_API/data/2022中国大模型发展白皮书.pdf"

    if not os.path.exists(test_file):
        print(f"❌ 测试文件不存在: {test_file}")
        return

    print(f"测试文件: {test_file}")
    print(f"文件大小: {os.path.getsize(test_file)} 字节")

    try:
        print("\n开始上传文件...")
        file_id = use_upload(test_file)
        print(f"✅ 文件上传成功!")
        print(f"文件ID: {file_id}")
        return file_id

    except Exception as e:
        print(f"❌ 文件上传失败: {e}")
        return None


if __name__ == "__main__":
    test_file_upload()
