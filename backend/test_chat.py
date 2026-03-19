#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
sys.path.append('.')

# 模拟Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'python222_admin.settings')
import django
django.setup()

from user.views import ChatView

def test_chat_with_file():
    """测试带文件的聊天功能"""
    print("=== 测试带文件的聊天功能 ===")
    
    # 创建聊天视图实例
    chat_view = ChatView()
    
    # 测试参数
    prompt = "你好，请介绍一下这个文档的主要内容"
    file_path = "AI_API/data/2022中国大模型发展白皮书.pdf"
    
    if not os.path.exists(file_path):
        print(f"❌ 测试文件不存在: {file_path}")
        return
    
    print(f"测试文件: {file_path}")
    print(f"用户问题: {prompt}")
    
    try:
        print("\n开始测试AI对话...")
        response = chat_view.ai_module(prompt, file_path)
        print(f"\n✅ AI回答:")
        print(response)
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")

def test_chat_without_file():
    """测试不带文件的聊天功能"""
    print("\n=== 测试不带文件的聊天功能 ===")
    
    # 创建聊天视图实例
    chat_view = ChatView()
    
    # 测试参数
    prompt = "你好，请介绍一下人工智能的发展趋势"
    file_path = ""  # 不提供文件路径
    
    print(f"用户问题: {prompt}")
    
    try:
        print("\n开始测试AI对话...")
        response = chat_view.ai_module(prompt, file_path)
        print(f"\n✅ AI回答:")
        print(response)
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")

if __name__ == "__main__":
    test_chat_with_file()
    test_chat_without_file() 