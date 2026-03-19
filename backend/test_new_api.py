#!/usr/bin/env python3
"""
测试新的知识库API功能
"""

import requests
import json
import os

# 服务器地址
BASE_URL = "http://localhost:8000"

def test_file_upload():
    """测试文件上传功能"""
    print("=== 测试文件上传功能 ===")
    
    # 创建一个测试文件
    test_file_path = "test_document.txt"
    with open(test_file_path, "w", encoding="utf-8") as f:
        f.write("这是一个测试文档，用于验证知识库上传功能。\n包含一些中文内容。")
    
    try:
        # 上传文件
        with open(test_file_path, "rb") as f:
            files = {"file": f}
            response = requests.post(f"{BASE_URL}/user/uploadFile", files=files)
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            if result.get("code") == 200:
                kb_id = result.get("kb_id")
                print(f"✅ 文件上传成功，kb_id: {kb_id}")
                return kb_id
            else:
                print(f"❌ 文件上传失败: {result.get('error')}")
                return None
        else:
            print(f"❌ HTTP请求失败: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ 测试异常: {e}")
        return None
    finally:
        # 清理测试文件
        if os.path.exists(test_file_path):
            os.remove(test_file_path)

def test_chat_without_knowledge_base():
    """测试纯文本对话功能"""
    print("\n=== 测试纯文本对话功能 ===")
    
    data = {
        "prompt": "你好，请介绍一下你自己",
        "conversation_id": "test_conversation_001"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/user/chat",
            headers={"Content-Type": "application/json"},
            data=json.dumps(data)
        )
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            if result.get("code") == 200:
                print(f"✅ 纯文本对话成功")
                print(f"AI回答: {result.get('response')[:100]}...")
                return True
            else:
                print(f"❌ 对话失败: {result.get('error')}")
                return False
        else:
            print(f"❌ HTTP请求失败: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 测试异常: {e}")
        return False

def test_chat_with_knowledge_base(kb_id):
    """测试基于知识库的对话功能"""
    print(f"\n=== 测试基于知识库的对话功能 (kb_id: {kb_id}) ===")
    
    data = {
        "prompt": "请总结一下这个文档的主要内容",
        "kb_id": kb_id,
        "conversation_id": "test_conversation_002"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/user/chat",
            headers={"Content-Type": "application/json"},
            data=json.dumps(data)
        )
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            if result.get("code") == 200:
                print(f"✅ 基于知识库的对话成功")
                print(f"AI回答: {result.get('response')[:100]}...")
                return True
            else:
                print(f"❌ 对话失败: {result.get('error')}")
                return False
        else:
            print(f"❌ HTTP请求失败: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 测试异常: {e}")
        return False

def test_error_cases():
    """测试错误情况"""
    print("\n=== 测试错误情况 ===")
    
    # 测试上传不支持的文件类型
    print("1. 测试上传不支持的文件类型...")
    test_file_path = "test_image.jpg"
    with open(test_file_path, "w") as f:
        f.write("fake image content")
    
    try:
        with open(test_file_path, "rb") as f:
            files = {"file": f}
            response = requests.post(f"{BASE_URL}/user/uploadFile", files=files)
        
        result = response.json()
        if result.get("code") == 400:
            print(f"✅ 正确拒绝不支持的文件类型: {result.get('error')}")
        else:
            print(f"❌ 应该拒绝不支持的文件类型")
    except Exception as e:
        print(f"❌ 测试异常: {e}")
    finally:
        if os.path.exists(test_file_path):
            os.remove(test_file_path)
    
    # 测试对话时缺少必要参数
    print("2. 测试对话时缺少必要参数...")
    data = {
        "conversation_id": "test_conversation_003"
        # 缺少 prompt 参数
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/user/chat",
            headers={"Content-Type": "application/json"},
            data=json.dumps(data)
        )
        
        result = response.json()
        if result.get("code") == 400:
            print(f"✅ 正确拒绝缺少必要参数的请求: {result.get('error')}")
        else:
            print(f"❌ 应该拒绝缺少必要参数的请求")
    except Exception as e:
        print(f"❌ 测试异常: {e}")

def main():
    """主测试函数"""
    print("开始测试新的知识库API功能...")
    print("=" * 50)
    
    # 测试文件上传
    kb_id = test_file_upload()
    
    # 测试纯文本对话
    test_chat_without_knowledge_base()
    
    # 如果有知识库ID，测试基于知识库的对话
    if kb_id:
        test_chat_with_knowledge_base(kb_id)
    else:
        print("\n⚠️ 跳过基于知识库的对话测试（文件上传失败）")
    
    # 测试错误情况
    test_error_cases()
    
    print("\n" + "=" * 50)
    print("测试完成！")

if __name__ == "__main__":
    main() 