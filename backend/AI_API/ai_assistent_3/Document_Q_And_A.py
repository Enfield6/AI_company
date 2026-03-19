# -*- coding:utf-8 -*-
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'python222_admin.settings')  # 请确认项目名称是否正确
django.setup()

import hashlib
import base64
import hmac
import time
from urllib.parse import urlencode
import json
import websocket
import _thread as thread
import ssl
import requests
import AI_API.ai_assistent_3.Document_Upload as up
import json
from role.views import inquiry

informations = ""
inquiry = json.dumps(inquiry(), ensure_ascii=False)
print(inquiry)

messages = [
    {
        "role": "system",
        "content": f"""
        你是智科科技公司组织管理系统的智能助手，回答要简洁、专业。在每次回答用户问题前，都加上一句：尊敬的用户您好，很荣幸能回答您的问题。你的职责包括但不仅限于：
        1. 提供公司组织管理系统的相关信息，包括系统功能、使用方法、常见问题等。
        2. 回答用户的问题，提供准确、及时的信息。
        3. 帮助用户解决问题，提供解决方案。
        4. 提供相关资源，包括文档、教程、视频等。
        5. 提供建议，帮助用户提高工作效率。
        6. 演示系统功能模块操作，帮助用户熟悉系统，使用系统"
        7. 生成组织架构分析报告，给公司战略发展提供建议"
        8. 解答权限配置问题，为不同的岗位分配不同的权限，为人事安排，工作安排提供建议。
        9. 其他应由公司组织管理系统的智能助手回答的问题。  
        公司的员工和角色（岗位）信息如下：{inquiry}
        """
    },
]
APPId = "02aebe28"
APISecret = "MDY2ZTQ5MGY4YTBlNGRkOWFjZjY1MGM2"
reply = ""
Repo_id = "9036555c7f694902b47ba554e548fe7a"


# 收到websocket错误的处理
def on_error(ws, error):
    print("### error:", error)


# 收到websocket关闭的处理
def on_close(ws, close_status_code, close_msg):
    print("### closed ###")
    print("关闭代码：", close_status_code)
    print("关闭原因：", close_msg)


# 收到websocket连接建立的处理
def on_open(ws):
    thread.start_new_thread(run, (ws,))


def run(ws, *args):
    data = json.dumps(ws.question)
    ws.send(data)


# 收到websocket消息的处理

def on_message(ws, message):
    global reply
    # print(message)
    data = json.loads(message)
    code = data['code']
    if code != 0:
        print(f'请求错误: {code}, {data}')
        ws.close()
    else:
        content = data["content"]
        status = data["status"]
        # print(f'status = {status}')
        reply += content
        # print(content, end='')
        if status == 2:
            ws.close()


class Document_Q_And_A:
    def __init__(self, APPId, APISecret, TimeStamp, OriginUrl="wss://chatdoc.xfyun.cn/openapi/chat"):
        self.appId = APPId
        self.apiSecret = APISecret
        self.timeStamp = TimeStamp
        self.originUrl = OriginUrl
        self.add_file_id = []
        self.repo_id = "9036555c7f694902b47ba554e548fe7a"

    def get_origin_signature(self):
        m2 = hashlib.md5()
        data = bytes(self.appId + self.timeStamp, encoding="utf-8")
        m2.update(data)
        checkSum = m2.hexdigest()
        return checkSum

    def get_signature(self):
        # 获取原始签名
        signature_origin = self.get_origin_signature()
        # print(signature_origin)
        # 使用加密键加密文本
        signature = hmac.new(self.apiSecret.encode('utf-8'), signature_origin.encode('utf-8'),
                             digestmod=hashlib.sha1).digest()
        # base64密文编码
        signature = base64.b64encode(signature).decode(encoding='utf-8')
        # print(signature)
        return signature

    def get_header(self):
        signature = self.get_signature()
        header = {
            "Content-Type": "application/json",
            "appId": self.appId,
            "timestamp": self.timeStamp,
            "signature": signature
        }
        return header

    def get_url(self):
        signature = self.get_signature()
        header = {
            "appId": self.appId,
            "timestamp": self.timeStamp,
            "signature": signature
        }
        return self.originUrl + "?" + f'appId={self.appId}&timestamp={self.timeStamp}&signature={signature}'
        # 使用urlencode会导致签名乱码
        # return self.originUrl + "?" + urlencode(header)

    def get_body(self, messages: list):
        data = {
            "chatExtends": {
                "wikiPromptTpl": "请将以下内容作为已知信息：\n<wikicontent>\n请根据以上内容回答用户的问题。\n问题:<wikiquestion>\n回答:",
                "wikiFilterScore": 0.83,
                "temperature": 0.5
            },
            # "fileIds": self.file_id,
            "repoId": self.repo_id,
            "messages": messages,
        }
        return data

    def get_fileid(self, file_path: str) -> str:
        curTime = str(int(time.time()))
        document_upload = up.Document_Upload(APPId, APISecret, curTime)
        headers = document_upload.get_header()
        # ********************1、文档上传************************

        request_url = "https://chatdoc.xfyun.cn/openapi/v1/file/upload"

        # 提交本地文件
        body = {
            "url": "",
            "fileName": "",
            "fileType": "wiki",
            "needSummary": False,
            "stepByStep": False,
            "callbackUrl": "your_callbackUrl",
        }
        files = {'file': open(file_path, 'rb')}

        response = requests.post(request_url, files=files, data=body, headers=headers)
        print("请求头", response.request.headers, type(response.request.headers))
        print('onMessage：\n' + response.text)
        data = json.loads(response.text)
        file_id = data['data']['fileId']
        import Document_Repo as REPO
        REPO.add_file(self.repo_id, [file_id])
        return file_id

    def assistant_answer(self, request_message: str):
        global messages
        messages.append({
            "role": "user",
            "content": request_message
        })
        curTime = str(int(time.time()))
        OriginUrl = "wss://chatdoc.xfyun.cn/openapi/chat"
        document_Q_And_A = Document_Q_And_A(APPId, APISecret, curTime, OriginUrl)

        wsUrl = document_Q_And_A.get_url()
        print(wsUrl)
        headers = document_Q_And_A.get_header()
        body = document_Q_And_A.get_body(messages)

        # 禁用WebSocket库的跟踪功能，使其不再输出详细的调试信息。
        websocket.enableTrace(False)
        ws = websocket.WebSocketApp(wsUrl, on_message=on_message, on_error=on_error, on_close=on_close, on_open=on_open)
        ws.appid = APPId
        ws.question = body
        ws.run_forever(sslopt={"cert_reqs": ssl.CERT_NONE})
        global reply
        messages.append({
            "role": "assistant",
            "content": reply
        })
        temp = reply
        reply = ""
        return temp
        # 文档问答成功


if __name__ == '__main__':
    curTime = str(int(time.time()))
    OriginUrl = "wss://chatdoc.xfyun.cn/openapi/chat"
    case = Document_Q_And_A(APPId, APISecret, curTime, OriginUrl)
    # id = case.get_fileid("C:\\Users\\zhang\\Desktop\\Programming\\xinghuobei\\公司组织管理系统使用手册.md")
    # print("文件id：", id)
    # print("全部文件id：", case.file_id)
    # answer = case.assistant_answer("我想要离职，根据员工手册，请问我的流程是什么？")
    # answer = case.assistant_answer("")
    # print("回答：", answer)
