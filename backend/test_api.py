#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json
import hashlib
import hmac
import base64
from datetime import datetime
from time import mktime
from urllib.parse import urlencode, urlparse
from wsgiref.handlers import format_date_time

def assemble_auth_url(request_url, method, api_key, api_secret):
    """构建认证URL"""
    u = urlparse(request_url)
    host = u.hostname
    path = u.path
    now = datetime.now()
    date = format_date_time(mktime(now.timetuple()))
    
    signature_origin = "host: {}\ndate: {}\n{} {} HTTP/1.1".format(host, date, method, path)
    signature_sha = hmac.new(api_secret.encode('utf-8'), signature_origin.encode('utf-8'),
                             digestmod=hashlib.sha256).digest()
    signature_sha = base64.b64encode(signature_sha).decode(encoding='utf-8')
    authorization_origin = "api_key=\"%s\", algorithm=\"%s\", headers=\"%s\", signature=\"%s\"" % (
        api_key, "hmac-sha256", "host date request-line", signature_sha)
    authorization = base64.b64encode(authorization_origin.encode('utf-8')).decode(encoding='utf-8')
    
    values = {
        "host": host,
        "date": date,
        "authorization": authorization
    }
    return request_url + "?" + urlencode(values)

def test_api_connection():
    """测试API连接"""
    appid = "02aebe28"
    api_key = "1b7be35b6ed9f41af962133cdd917f52"
    api_secret = "MDY2ZTQ5MGY4YTBlNGRkOWFjZjY1MGM2"
    
    print("=== API配置信息 ===")
    print(f"APPID: {appid}")
    print(f"API Key: {api_key}")
    print(f"API Secret: {api_secret}")
    print()
    
    # 测试1: 检查API密钥格式
    print("=== 测试1: API密钥格式检查 ===")
    if len(api_key) != 32:
        print(f"❌ API Key长度异常: {len(api_key)} (应为32位)")
    else:
        print("✅ API Key长度正确")
    
    if len(api_secret) != 32:
        print(f"❌ API Secret长度异常: {len(api_secret)} (应为32位)")
    else:
        print("✅ API Secret长度正确")
    
    # 测试2: 尝试获取知识库列表
    print("\n=== 测试2: 知识库列表查询 ===")
    try:
        url = 'https://sparkcube-api.xf-yun.com/v1/knowledge/list'
        auth_url = assemble_auth_url(url, 'GET', api_key, api_secret)
        headers = {'x-appid': appid}
        
        print(f"请求URL: {auth_url}")
        response = requests.get(auth_url, headers=headers, timeout=10)
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            if result.get('code') == 0:
                print("✅ API连接正常")
            else:
                print(f"❌ API返回错误: {result.get('message')}")
        else:
            print(f"❌ HTTP请求失败: {response.status_code}")
            
    except Exception as e:
        print(f"❌ 请求异常: {e}")
    
    # 测试3: 尝试创建知识库
    print("\n=== 测试3: 知识库创建测试 ===")
    try:
        url = 'https://sparkcube-api.xf-yun.com/v1/knowledge/create'
        auth_url = assemble_auth_url(url, 'POST', api_key, api_secret)
        headers = {'x-appid': appid}
        data = {"kb_id": "test_kb_001"}
        
        print(f"请求URL: {auth_url}")
        response = requests.post(auth_url, data=data, headers=headers, timeout=10)
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            if result.get('code') == 0:
                print("✅ 知识库创建成功")
            elif result.get('code') == 80065:
                print("❌ auth limit - API配额限制")
            else:
                print(f"❌ API返回错误: {result.get('message')}")
        else:
            print(f"❌ HTTP请求失败: {response.status_code}")
            
    except Exception as e:
        print(f"❌ 请求异常: {e}")

if __name__ == "__main__":
    test_api_connection() 