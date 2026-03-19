# -*- coding:utf-8 -*-
import hashlib
import base64
import hmac
import time
import random
from urllib.parse import urlencode
import json
import requests
from requests_toolbelt.multipart.encoder import MultipartEncoder
import AI_API.ai_assistent_3.Document_Q_And_A as QA


class Document_Repo:
    def __init__(self, APPId, APISecret, timestamp):
        self.APPId = APPId
        self.APISecret = APISecret
        self.Timestamp = timestamp

    def get_origin_signature(self):
        m2 = hashlib.md5()
        data = bytes(self.APPId + self.Timestamp, encoding="utf-8")
        m2.update(data)
        checkSum = m2.hexdigest()
        return checkSum

    def get_signature(self):
        # 统一使用与Document_Upload.py相同的签名逻辑
        auth_data = (self.APPId + self.Timestamp).encode('utf-8')
        signature_origin = hashlib.md5(auth_data).hexdigest()
        sign = hmac.new(self.APISecret.encode('utf-8'),
                        signature_origin.encode('utf-8'),
                        hashlib.sha1)
        return base64.b64encode(sign.digest()).decode('utf-8')

    def get_header(self):
        signature = self.get_signature()
        header = {
            "appId": self.APPId,
            "timestamp": self.Timestamp,
            "signature": signature,
        }
        return header


###############################知识库创建接口#########################################
def create_repo(repoName, repoDesc=None, repoTags=None):
    request_url = "https://chatdoc.xfyun.cn/openapi/v1/repo/create"
    body = {
        "repoName": repoName,
        "repoDesc": repoDesc,
        "repoTags": repoTags,
    }
    response = requests.post(request_url, json=body, headers=headers)

    print("请求头", response.request.headers, type(response.request.headers))
    print('onMessage：\n' + response.text)


################################添加文件##############################################
def add_file(repoId, add_fileIds):
    request_url = "https://chatdoc.xfyun.cn/openapi/v1/repo/file/add"
    body = {
        "repoId": repoId,
        "fileIds": add_fileIds,
    }
    response = requests.post(request_url, json=body, headers=headers)
    print("请求头", response.request.headers, type(response.request.headers))
    print('onMessage：\n' + response.text)


########################################知识库列表#############################################
def repo_list():
    request_url = "https://chatdoc.xfyun.cn/openapi/v1/repo/list"
    body = {
        "repoName": "",
        "currentPage": 1,
        "pageSize": 10
    }

    response = requests.post(request_url, json=body, headers=headers)
    print("请求头", response.request.headers, type(response.request.headers))
    print('onMessage：\n' + response.text)


#######################################知识库详情##############################################

def repo_info():
    request_url = "https://chatdoc.xfyun.cn/openapi/v1/repo/info"
    body = {
        "repoId": ""
    }
    response = requests.post(request_url, data=body, headers=headers)
    print("请求头", response.request.headers, type(response.request.headers))
    print('onMessage：\n' + response.text)


##################################知识库文件列表###################################################
def file_list():
    request_url = "https://chatdoc.xfyun.cn/openapi/v1/repo/file/list"
    body = {
        "repoId": QA.Repo_id,
        "fileName": "",
        "extName": "",
        "currentPage": 1,
        "pageSize": 10
    }
    response = requests.post(request_url, json=body, headers=headers)
    print("请求头", response.request.headers, type(response.request.headers))
    print('onMessage：\n' + response.text)


#######################################移除文件###################################################
def remove_file(repoId: str, remove_fileIds: list):
    request_url = "https://chatdoc.xfyun.cn/openapi/v1/repo/file/remove"
    body = {
        "repoId": repoId,
        "fileIds": remove_fileIds
    }
    response = requests.post(request_url, json=body, headers=headers)
    print("请求头", response.request.headers, type(response.request.headers))
    print('onMessage：\n' + response.text)


APPId = "02aebe28"
APISecret = "MDY2ZTQ5MGY4YTBlNGRkOWFjZjY1MGM2"

curTime = str(int(time.time()))

document_Repo = Document_Repo(APPId, APISecret, curTime)
headers = document_Repo.get_header()
if __name__ == '__main__':
    # 先去 开放平台控制台（https://console.xfyun.cn）创建应用，获取下列应用信息进行替换

    # create_repo("company_assistant")
    # add_file("9036555c7f694902b47ba554e548fe7a", ["6423144c4d11459885abb3a38fcb9d8b", "2fedb5719187465c805765ce5eac8f20"])
    add_file(QA.Repo_id, ["25c0a15ce0e64a01a772ec1f449df0fa"])
    file_list()
    # remove_file(QA.Repo_id, ["2fedb5719187465c805765ce5eac8f20"])
    pass

    ########################################知识库删除##############################################

    # request_url = "https://chatdoc.xfyun.cn/openapi/v1/repo/del"
    # body = {
    #   "repoId": "",
    # }
    # response = requests.post(request_url, data=body, headers=headers)
    # print("请求头", response.request.headers, type(response.request.headers))
    # print('onMessage：\n' + response.text)
