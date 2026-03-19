import json
import os
import requests
import websocket
import _thread as thread
import base64
import datetime
import hashlib
import hmac
import time
from urllib.parse import urlparse
import ssl
from datetime import datetime
from time import mktime
from urllib.parse import urlencode
from wsgiref.handlers import format_date_time

# 鉴权部分
def assemble_auth_url(request_url, method, api_key, api_secret):
    """构建鉴权URL"""
    u = urlparse(request_url)
    host = u.hostname
    path = u.path
    now = datetime.now()
    date = format_date_time(mktime(now.timetuple()))
    
    signature_origin = "host: {}\ndate: {}\n{} {} HTTP/1.1".format(host, date, method, path)
    signature_sha = hmac.new(api_secret.encode('utf-8'), signature_origin.encode('utf-8'),
                             digestmod=hashlib.sha256).digest()
    signature_sha_base64 = base64.b64encode(signature_sha).decode(encoding='utf-8')
    
    authorization_origin = f'api_key="{api_key}", algorithm="hmac-sha256", headers="host date request-line", signature="{signature_sha_base64}"'
    authorization = base64.b64encode(authorization_origin.encode('utf-8')).decode(encoding='utf-8')
    
    values = {
        "authorization": authorization,
        "date": date,
        "host": host
    }
    
    return request_url + '?' + urlencode(values)

class KnowledgeBaseAPI:
    """星火知识库API封装"""
    
    def __init__(self, appid, api_key, api_secret):
        self.appid = appid
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = "https://sparkcube-api.xf-yun.com"
        
    def create_knowledge_base(self, kb_id):
        """创建知识库"""
        url = f"{self.base_url}/v1/knowledge/create"
        auth_url = assemble_auth_url(url, 'POST', self.api_key, self.api_secret)
        
        headers = {
            'x-appid': self.appid,
            'Content-Type': 'application/json'
        }
        
        data = {
            "kb_id": kb_id
        }
        
        try:
            response = requests.post(auth_url, headers=headers, json=data)
            result = response.json()
            
            if result.get('code') == 0:
                print(f"知识库创建成功：{kb_id}")
                return True
            else:
                print(f"知识库创建失败：{result.get('message')}")
                return False
                
        except Exception as e:
            print(f"创建知识库异常：{e}")
            return False
    
    def upload_file(self, file_path, kb_id):
        """上传文件到知识库"""
        url = f"{self.base_url}/v1/files"
        auth_url = assemble_auth_url(url, 'POST', self.api_key, self.api_secret)
        
        headers = {
            'x-appid': self.appid
        }
        
        data = {
            "purpose": "file-extract",
            "kb_id": kb_id
        }
        
        try:
            with open(file_path, 'rb') as f:
                files = {'file': (os.path.basename(file_path), f, 'application/octet-stream')}
                response = requests.post(auth_url, headers=headers, data=data, files=files)
            
            result = response.json()
            
            if result.get('code') == 0:
                file_id = result['result']['file_id']
                print(f"文件上传成功，file_id: {file_id}")
                return file_id
            else:
                error_msg = result.get('message', '未知错误')
                print(f"文件上传失败：{error_msg}")
                raise Exception(f"文件上传失败：{error_msg}")
                
        except Exception as e:
            print(f"文件上传异常：{e}")
            raise
    
    def chat_with_knowledge_base(self, question, kb_id, conversation_id=None):
        """与知识库对话"""
        # WebSocket URL
        ws_url = "wss://sparkcube-api.xf-yun.com/v1/chat"
        
        # 构建WebSocket URL
        ws_auth_url = assemble_auth_url(ws_url, 'GET', self.api_key, self.api_secret)
        
        # 构建请求参数
        params = {
            "header": {
                "app_id": self.appid,
                "uid": "123456"
            },
            "parameter": {
                "chat": {
                    "domain": "general",
                    "temperature": 0.5,
                    "max_tokens": 4096
                }
            },
            "payload": {
                "message": {
                    "text": [
                        {
                            "role": "user",
                            "content": question
                        }
                    ]
                },
                "knowledge": {
                    "kb_id": kb_id
                }
            }
        }
        
        if conversation_id:
            params["payload"]["message"]["text"][0]["conversation_id"] = conversation_id
        
        # 使用WebSocket进行对话
        return self._websocket_chat(ws_auth_url, params)
    
    def _websocket_chat(self, ws_url, params):
        """WebSocket对话实现"""
        answer = ""
        
        def on_message(ws, message):
            nonlocal answer
            try:
                data = json.loads(message)
                code = data['header']['code']
                
                if code != 0:
                    print(f'请求错误: {code}, {data}')
                    answer = f"错误: {data.get('header', {}).get('message', '未知错误')}"
                    ws.close()
                    return
                
                if 'payload' in data and 'choices' in data['payload']:
                    choices = data["payload"]["choices"]
                    if 'text' in choices and len(choices['text']) > 0:
                        content = choices["text"][0]["content"]
                        answer += content
                        
                        if data['header']['status'] == 2:
                            print(f"完整回答: {answer}")
                            ws.close()
                        elif choices.get("status") == 2:
                            print(f"完整回答: {answer}")
                            ws.close()
                    else:
                        print(f"响应结构异常 - choices.text: {choices}")
                else:
                    print(f"响应结构异常 - payload: {data.get('payload', {})}")
                    
            except Exception as e:
                print(f"处理响应时出错: {e}")
                print(f"响应数据: {data}")
                answer = f"处理响应时出错: {str(e)}"
                ws.close()
        
        def on_error(ws, error):
            print("### error:", error)
            nonlocal answer
            answer = f"WebSocket错误: {str(error)}"
        
        def on_close(ws, one, two):
            print("WebSocket连接关闭")
        
        def on_open(ws):
            def run():
                ws.send(json.dumps(params))
            thread.start_new_thread(run, ())
        
        try:
            websocket.enableTrace(False)
            ws = websocket.WebSocketApp(
                ws_url, 
                on_message=on_message, 
                on_error=on_error, 
                on_close=on_close, 
                on_open=on_open
            )
            ws.run_forever(sslopt={"cert_reqs": ssl.CERT_NONE})
            
            # 等待回答完成
            timeout = 60
            start_time = time.time()
            while answer == "":
                if time.time() - start_time > timeout:
                    raise TimeoutError("AI响应超时")
                time.sleep(0.1)
            
            return answer
            
        except Exception as e:
            print(f"WebSocket对话异常：{e}")
            raise

def use_knowledge_base_upload(file_path: str, kb_id: str = None) -> str:
    """使用知识库API上传文件"""
    appid = "02aebe28"
    api_key = "1b7be35b6ed9f41af962133cdd917f52"
    api_secret = "MDY2ZTQ5MGY4YTBlNGRkOWFjZjY1MGM2"
    
    # 如果没有指定知识库ID，使用默认的
    if not kb_id:
        kb_id = "content_longctx_repo_1"
    
    try:
        # 验证文件存在
        if not os.path.exists(file_path):
            raise ValueError(f"文件路径不存在：{file_path}")
        
        file_size = os.path.getsize(file_path)
        if file_size == 0:
            raise ValueError("上传文件内容为空")
        
        print(f"开始上传文件到知识库：{file_path}")
        print(f"文件大小：{file_size} 字节")
        
        # 检查文件大小限制
        if file_size > 10 * 1024 * 1024:
            raise ValueError(f"文件过大：{file_size} 字节，超过10MB限制")
        
        # 创建知识库API对象
        kb_api = KnowledgeBaseAPI(appid, api_key, api_secret)
        
        # 尝试创建知识库（如果不存在）
        kb_api.create_knowledge_base(kb_id)
        
        # 上传文件
        file_id = kb_api.upload_file(file_path, kb_id)
        
        return file_id
        
    except Exception as e:
        print(f"知识库文件上传异常：{str(e)}")
        raise

def chat_with_knowledge_base(question: str, kb_id: str, conversation_id: str = None) -> str:
    """与知识库对话"""
    appid = "02aebe28"
    api_key = "1b7be35b6ed9f41af962133cdd917f52"
    api_secret = "MDY2ZTQ5MGY4YTBlNGRkOWFjZjY1MGM2"
    
    try:
        kb_api = KnowledgeBaseAPI(appid, api_key, api_secret)
        response = kb_api.chat_with_knowledge_base(question, kb_id, conversation_id)
        return response
        
    except Exception as e:
        print(f"知识库对话异常：{str(e)}")
        raise

if __name__ == '__main__':
    # 测试知识库功能
    appid = "02aebe28"
    api_key = "1b7be35b6ed9f41af962133cdd917f52"
    api_secret = "MDY2ZTQ5MGY4YTBlNGRkOWFjZjY1MGM2"
    kb_id = "content_longctx_repo_1"
    
    kb_api = KnowledgeBaseAPI(appid, api_key, api_secret)
    
    # 测试创建知识库
    print("测试创建知识库...")
    kb_api.create_knowledge_base(kb_id)
    
    # 测试上传文件
    print("测试上传文件...")
    file_path = "AI_API/data/2022中国大模型发展白皮书.pdf"
    if os.path.exists(file_path):
        file_id = kb_api.upload_file(file_path, kb_id)
        print(f"文件上传成功，file_id: {file_id}")
        
        # 测试对话
        print("测试知识库对话...")
        question = "请总结一下这个文档的主要内容"
        response = kb_api.chat_with_knowledge_base(question, kb_id)
        print(f"AI回答: {response}")
    else:
        print(f"测试文件不存在: {file_path}") 