import json
import os
import requests

# 鉴权部分
from datetime import datetime
from wsgiref.handlers import format_date_time
from time import mktime
import hashlib
import base64
import hmac
from urllib.parse import urlencode
from urllib.parse import urlparse


# build  auth request url
# method="GET"  if  ws(s) or GET;
# method="POST" if POST
def assemble_auth_url(request_url, method, api_key, api_secret):
    u = urlparse(request_url)
    host = u.hostname
    path = u.path
    now = datetime.now()
    date = format_date_time(mktime(now.timetuple()))
    # print(date)
    # date = "Thu, 12 Dec 2019 01:57:27 GMT"
    signature_origin = "host: {}\ndate: {}\n{} {} HTTP/1.1".format(host, date, method, path)
    # print(signature_origin)
    signature_sha = hmac.new(api_secret.encode('utf-8'), signature_origin.encode('utf-8'),
                             digestmod=hashlib.sha256).digest()
    signature_sha = base64.b64encode(signature_sha).decode(encoding='utf-8')
    authorization_origin = "api_key=\"%s\", algorithm=\"%s\", headers=\"%s\", signature=\"%s\"" % (
        api_key, "hmac-sha256", "host date request-line", signature_sha)
    authorization = base64.b64encode(authorization_origin.encode('utf-8')).decode(encoding='utf-8')
    # print(authorization_origin)
    values = {
        "host": host,
        "date": date,
        "authorization": authorization
    }

    return request_url + "?" + urlencode(values)


# 知识库管理
class knowledgeBase:
    def __init__(self, appid, apikey, apisecret, name):
        self.appid = appid
        self.apikey = apikey
        self.apisecret = apisecret
        self.name = name

    def createBase(self):
        url = 'https://sparkcube-api.xf-yun.com/v1/knowledge/create'
        authurl = assemble_auth_url(url, 'POST', self.apikey, self.apisecret)
        header = {
            'x-appid': self.appid
        }
        body = {
            "kb_id": self.name
        }
        # data = f"kb_id={self.name}"
        response = requests.post(authurl, data=body, headers=header).text

        return response


# 文件管理
class FileManage:
    def __init__(self, appid, apikey, apisecret, path):
        self.appid = appid
        self.apikey = apikey
        self.apisecret = apisecret
        self.path = path

    # 文件上传
    def fileUpload(self, name):
        url = 'https://sparkcube-api.xf-yun.com/v1/files'
        authurl = assemble_auth_url(url, 'POST', self.apikey, self.apisecret)
        header = {
            "x-appid": self.appid
        }
        data = {
            "purpose": "file-extract",
            "kb_id": name
        }
        files = {
            'file': (self.path, open(self.path, 'rb'), 'text/plain')
        }
        response = requests.post(authurl, data=data, files=files, headers=header).text

        return response

    def filedel(self, fileid):
        url = f'https://sparkcube-api.xf-yun.com/v1/files/{fileid}'
        authurl = assemble_auth_url(url, "DELETE", self.apikey, self.apisecret)
        header = {
            "x-appid": self.appid
        }
        authurl = url + "?purpose=file-extract"
        response = requests.delete(url, headers=header).text

        return response


def use_upload(file_path: str) -> str:
    appid = "02aebe28"
    apikey = "1b7be35b6ed9f41af962133cdd917f52"
    apisecret = "MDY2ZTQ5MGY4YTBlNGRkOWFjZjY1MGM2"
    name = "content_longctx_repo_1"  # 知识库id示例   XXXXXXXX建议用appid区分,XXX为编号

    try:
        # 验证文件存在
        if not os.path.exists(file_path):
            raise ValueError(f"文件路径不存在：{file_path}")

        file_size = os.path.getsize(file_path)
        if file_size == 0:
            raise ValueError("上传文件内容为空")

        print(f"开始上传文件：{file_path}")
        print(f"文件大小：{file_size} 字节")

        # 检查文件大小限制（假设限制为10MB）
        if file_size > 10 * 1024 * 1024:
            raise ValueError(f"文件过大：{file_size} 字节，超过10MB限制")

        # step2:创建文件管理对象
        fm = FileManage(appid, apikey, apisecret, file_path)

        resp = fm.fileUpload(name)
        print(f"星火API响应：{resp}")

        result = json.loads(resp)
        if result.get('code') != 0:
            error_code = result.get('code')
            error_msg = result.get('message', '未知错误')
            print(f"API错误代码：{error_code}")
            print(f"API错误信息：{error_msg}")

            # 根据错误代码提供具体的诊断信息
            if error_code == 80065:  # auth limit
                print("诊断信息：")
                print("1. API密钥可能已过期或无效")
                print("2. API配额可能已用完")
                print("3. 请检查appid、apikey、apisecret是否正确")
                print("4. 请登录星火API控制台检查配额使用情况")
            elif error_code == 80066:  # file too large
                print("诊断信息：文件过大，请压缩文件后重试")
            elif error_code == 80067:  # unsupported file type
                print("诊断信息：不支持的文件类型，请检查文件格式")
            else:
                print("诊断信息：未知API错误，请检查网络连接和API配置")

            raise Exception(f"文件上传失败：{error_msg}")

        print("文件上传成功：", result)
        return result["result"]["file_id"]

    except json.JSONDecodeError as e:
        print(f"JSON解析错误：{e}")
        print(f"原始响应：{resp}")
        raise Exception("API响应格式错误")
    except requests.RequestException as e:
        print(f"网络请求错误：{e}")
        raise Exception(f"网络连接失败：{e}")
    except Exception as e:
        print(f"文件上传异常：{str(e)}")
        raise  # 将异常抛出给调用方


if __name__ == '__main__':
    appid = "02aebe28"
    apikey = "1b7be35b6ed9f41af962133cdd917f52"
    apisecret = "MDY2ZTQ5MGY4YTBlNGRkOWFjZjY1MGM2"
    name = "content_longctx_repo_1"  # 知识库id示例   XXXXXXXX建议用appid区分,XXX为编号

    # #step1:创建知识库对象
    # kb = knowledgeBase(appid,apikey,apisecret,name)

    # # 创建知识库
    # resp = kb.createBase()

    # step2:创建文件管理对象
    fm = FileManage(appid, apikey, apisecret, "../data/2022中国大模型发展白皮书.pdf")

    # 文档上传
    resp = fm.fileUpload(name)

    print(resp)
