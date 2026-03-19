import base64
import hashlib
import json
import os
import random
import time
import uuid
from datetime import datetime
from io import BytesIO

from captcha.image import ImageCaptcha
from django.core.cache import cache
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

from rest_framework_jwt.settings import api_settings

from python222_admin import settings
from user.models import SysUser, SysUserSerializer, SysRole, SysMenu, SysMenuSerializer, SysUserRole
import AI_API.ai_assistent_3.Document_Q_And_A as ai
from role.views import inquiry


# Create your views here.
class LoginView(View):

    # 构造菜单树
    def buildTreeMenu(self, sysMenuList):
        resultMenuList: list[SysMenu] = list()
        for menu in sysMenuList:
            # 寻找子节点
            for e in sysMenuList:
                if e.parent_id == menu.id:
                    if not hasattr(menu, "children"):
                        menu.children = list()
                    menu.children.append(e)
            # 判断父节点，添加到集合
            if menu.parent_id == 0:
                resultMenuList.append(menu)
        return resultMenuList

    def post(self, request):
        # data = json.loads(request.body.decode("utf-8"))
        username = request.GET.get('username')
        password = request.GET.get('password')
        code = request.GET.get('code')  # 用户填写的验证码
        uuid = request.GET.get('uuid')
        token = ''
        print(password, hashlib.md5(password.encode()).hexdigest())
        captcha = cache.get(uuid)
        print("captcha", captcha)
        if captcha == '' or captcha.lower() != code.lower():  # 判断验证码
            return JsonResponse({'code': 500, 'info': '验证码错误！'})
        try:
            user = SysUser.objects.get(username=username, password=hashlib.md5(password.encode()).hexdigest())
            jwt_payload_handler = api_settings.JWT_PAYLOAD_HANDLER
            jwt_encode_handler = api_settings.JWT_ENCODE_HANDLER
            # 将用户对象传递进去，获取到该对象的属性值
            payload = jwt_payload_handler(user)
            # 添加角色声明到payload
            # 管理员默认角色
            # 管理员角色处理
            payload['roles'] = ['admin']
            # 管理员直接返回，不进入普通用户流程
            menuList = SysMenu.objects.all()
            sysMenuList = self.buildTreeMenu(sorted(menuList, key=lambda x: x.order_num))
            serializerMenuList = [SysMenuSerializer(menu).data for menu in sysMenuList]
            # 生成JWT token
            payload = jwt_payload_handler(user)
            payload['roles'] = ['admin']
            token = jwt_encode_handler(payload)
            # roleList = SysRole.objects.raw("select id,role_id from sys_user_role where user_id=" + str(user.id))
            # 判断超级管理员
            if user.username == 'admin':
                # 管理员独立处理流程
                menuList = SysMenu.objects.all()
                sysMenuList = self.buildTreeMenu(sorted(menuList, key=lambda x: x.order_num))
                serializerMenuList = [SysMenuSerializer(menu).data for menu in sysMenuList]
                print('管理员菜单:', serializerMenuList)
                return JsonResponse({
                    'code': 200,
                    'user': SysUserSerializer(user).data,
                    'token': token,
                    'roles': ['admin'],
                    'menuList': serializerMenuList
                })

            else:
                # 普通用户处理流程
                roleList = list(SysRole.objects.filter(sysuserrole__user=user.id).all())
                print('普通用户角色:', [r.name for r in roleList])
                menuSet = set(SysMenu.objects.filter(sysrolemenu__role__in=roleList))

                for role in roleList:
                    menuSet.update(SysMenu.objects.filter(sysrolemenu__role=role))

                sorted_menuList = sorted(menuSet, key=lambda x: x.order_num if x.order_num else 0)
                sysMenuList = self.buildTreeMenu(sorted_menuList) if sorted_menuList else []
                serializerMenuList = [SysMenuSerializer(menu).data for menu in sysMenuList] if sysMenuList else []



        except Exception as e:
            print(e)
            import traceback
            error_msg = traceback.format_exc()
            print(f'登录完整错误日志：{error_msg}')
            return JsonResponse({'code': 500, 'info': f'登录失败：{str(e)}', 'debug': error_msg})
        # 验证角色数据
        final_roles = [role.name for role in roleList] if roleList else []
        print('最终角色列表：', final_roles)
        print('最终返回数据:', {
            'roles': [role.name for role in roleList],
            'menuList': serializerMenuList
        })
        return JsonResponse({
            'code': 200,
            'user': SysUserSerializer(user).data,
            'token': token,
            'roles': [role.name for role in roleList],
            'menuList': serializerMenuList
        })


class InfoView(View):

    def get(self, request):
        token = request.META.get('HTTP_AUTHORIZATION')
        jwt_decode_handler = api_settings.JWT_DECODE_HANDLER
        print("result=", jwt_decode_handler(token))


# 用户角色授权
class GrantRole(View):

    def post(self, request):
        data = json.loads(request.body.decode("utf-8"))
        user_id = data['id']
        roleIdList = data['roleIds']
        print(user_id, roleIdList)
        SysUserRole.objects.filter(user_id=user_id).delete()  # 删除用户角色关联表中的指定用户数据
        for roleId in roleIdList:
            userRole = SysUserRole(user_id=user_id, role_id=roleId)
            userRole.save()
        return JsonResponse({'code': 200})


class PwdView(View):

    def post(self, request):
        data = json.loads(request.body.decode("utf-8"))
        id = data['id']
        oldPassword = data['oldPassword']
        newPassword = data['newPassword']
        obj_user = SysUser.objects.get(id=id)
        if obj_user.password == hashlib.md5(oldPassword.encode()).hexdigest():
            obj_user.password = hashlib.md5(newPassword.encode()).hexdigest()
            obj_user.update_time = datetime.now().date()
            obj_user.save()
            return JsonResponse({'code': 200})
        else:
            return JsonResponse({'code': 500, 'errorInfo': '原密码错误！'})


class SaveView(View):

    def post(self, request):
        data = json.loads(request.body.decode("utf-8"))
        if data['id'] == -1:  # 添加
            obj_sysUser = SysUser(username=data['username'], password=data['password'],
                                  email=data['email'], phonenumber=data['phonenumber'],
                                  status=data['status'],
                                  remark=data['remark'])
            obj_sysUser.create_time = datetime.now().date()
            obj_sysUser.avatar = 'default.jpg'
            obj_sysUser.password = hashlib.md5("123456".encode()).hexdigest()
            obj_sysUser.save()
        else:  # 修改
            obj_sysUser = SysUser(id=data['id'], username=data['username'], password=data['password'],
                                  avatar=data['avatar'], email=data['email'], phonenumber=data['phonenumber'],
                                  login_date=data['login_date'], status=data['status'], create_time=data['create_time'],
                                  update_time=data['update_time'], remark=data['remark'])
            obj_sysUser.update_time = datetime.now().date()
            obj_sysUser.save()
        return JsonResponse({'code': 200})


# 用户状态修改
class StatusView(View):

    def post(self, request):
        data = json.loads(request.body.decode("utf-8"))
        id = data['id']
        status = data['status']
        user_object = SysUser.objects.get(id=id)
        user_object.status = status
        user_object.save()
        return JsonResponse({'code': 200})


# 大模型对话视图
class ChatView(View):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    # def ai_module(self, prompt: str, kb_id: str = None):
    #     """
    #     新的AI模块，支持纯文本对话和基于知识库的对话
    #     """
    #     try:
    #
    #         if kb_id:
    #             # 有知识库ID，使用知识库对话
    #             print(f"使用知识库进行对话：{kb_id}")
    #             from AI_API.ai_the_second_edtion.knowledge_base_api import chat_with_knowledge_base
    #             response = chat_with_knowledge_base(prompt, kb_id)
    #             return response
    #         else:
    #             # 无知识库ID，纯文本对话
    #             print("进行纯文本对话")
    #             content = [
    #                 {
    #                     "type": "text",
    #                     "text": prompt
    #                 }
    #             ]
    #             print("星火:", end="")
    #             import AI_API.ai_the_second_edtion.SparkApi2
    #             AI_API.ai_the_second_edtion.SparkApi2.answer = ""
    #             AI_API.ai_the_second_edtion.SparkApi2.main(ai.appid, ai.api_key, ai.api_secret, ai.Spark_url, ai.domain,
    #                                                        content)
    #
    #             timeout = 60
    #             start_time = time.time()
    #             while AI_API.ai_the_second_edtion.SparkApi2.answer == "":
    #                 if time.time() - start_time > timeout:
    #                     raise TimeoutError("AI响应超时")
    #                 time.sleep(0.1)
    #
    #             temp = AI_API.ai_the_second_edtion.SparkApi2.answer
    #             AI_API.ai_the_second_edtion.SparkApi2.answer = ""
    #             return temp
    #
    #     except Exception as e:
    #         print(f"AI模块异常：{str(e)}")
    #         if "auth limit" in str(e).lower():
    #             return "抱歉，当前AI服务暂时不可用，可能是由于API配额限制。请稍后再试或联系管理员。"
    #         elif "超时" in str(e):
    #             return "抱歉，AI响应超时，请稍后再试。"
    #         else:
    #             return f"AI服务出现异常：{str(e)}"

    def ai_module2(self, prompt: str, kb_id: str = None) -> str:
        curTime = str(int(time.time()))
        OriginUrl = "wss://chatdoc.xfyun.cn/openapi/chat"
        case = ai.Document_Q_And_A(ai.APPId, ai.APISecret, curTime, OriginUrl)
        answer = case.assistant_answer(prompt)
        return answer

    def post(self, request):
        try:
            data = json.loads(request.body.decode("utf-8"))
            user_message = data.get('prompt')
            kb_id = data.get('kb_id')  # 改为接收kb_id而不是file_id

            # 验证必要参数
            if not user_message:
                return JsonResponse({
                    'code': 400,
                    'error': '缺少必要参数：prompt'
                })

            conversation_id = data.get('conversation_id', str(uuid.uuid4()))

            # 调用ai_module获取响应
            # assistant_response = self.ai_module(user_message, kb_id)
            assistant_response = self.ai_module2(user_message, kb_id)
            print("公司智能助手:", assistant_response)
            return JsonResponse({
                'code': 200,
                'response': assistant_response,
                'conversation_id': conversation_id
            })

        except json.JSONDecodeError:
            return JsonResponse({
                'code': 400,
                'error': '请求数据格式错误'
            })
        except Exception as e:
            import traceback
            error_msg = traceback.format_exc()
            print(f"聊天视图异常：{error_msg}")
            return JsonResponse({
                'code': 500,
                'error': str(e),
                'debug': error_msg
            })


# 重置密码
class PasswordView(View):

    def get(self, request):
        id = request.GET.get("id")
        user_object = SysUser.objects.get(id=id)
        user_object.password = hashlib.md5("123456".encode()).hexdigest()
        user_object.update_time = datetime.now().date()
        user_object.save()
        return JsonResponse({'code': 200})


class TestView(View):

    def post(self, request):
        return JsonResponse({'code': 200, 'info': '测试！'})


# 用户名验证
class CheckView(View):

    def post(self, request):
        data = json.loads(request.body.decode("utf-8"))
        username = data['username']
        print("username=", username)
        if SysUser.objects.filter(username=username).exists():
            return JsonResponse({'code': 500})
        else:
            return JsonResponse({'code': 200})


# 用户基本操作
class ActionView(View):

    def get(self, request):
        """
        根据id获取用户信息
        :param request:
        :return:
        """
        id = request.GET.get("id")
        user_object = SysUser.objects.get(id=id)
        return JsonResponse({'code': 200, 'user': SysUserSerializer(user_object).data})

    def delete(self, request):
        """
        删除操作
        :param request:
        :return:
        """
        idList = json.loads(request.body.decode("utf-8"))
        SysUserRole.objects.filter(user_id__in=idList).delete()
        SysUser.objects.filter(id__in=idList).delete()
        return JsonResponse({'code': 200})


# 用户信息查询
class SearchView(View):

    def post(self, request):
        data = json.loads(request.body.decode("utf-8"))
        pageNum = data['pageNum']  # 当前页
        pageSize = data['pageSize']  # 每页大小
        query = data['query']  # 查询参数
        print(pageSize, pageNum)
        userListPage = Paginator(SysUser.objects.filter(username__icontains=query), pageSize).page(pageNum)
        obj_users = userListPage.object_list.values()  # 转成字典
        users = list(obj_users)  # 把外层的容器转为List
        for user in users:
            userId = user['id']
            # roleList = SysRole.objects.raw("select id,user_id,role_id from sys_user_role where user_id=" + str(userId))
            roleList = SysRole.objects.raw(
                "select id,name from sys_role where id in (select role_id from sys_user_role where user_id=" + str(
                    userId) + ")")
            roles = ",".join([role.name for role in roleList])
            roleListDict = []
            for role in roleList:
                roleDict = {}
                roleDict['id'] = role.id
                roleDict['name'] = role.name
                roleListDict.append(roleDict)

            user['roleList'] = roleListDict
        total = SysUser.objects.filter(username__icontains=query).count()
        return JsonResponse(
            {'code': 200, 'userList': users, 'total': total})


class AvatarView(View):

    def post(self, request):
        data = json.loads(request.body.decode("utf-8"))
        id = data['id']
        avatar = data['avatar']
        obj_user = SysUser.objects.get(id=id)
        obj_user.avatar = avatar
        obj_user.save()
        return JsonResponse({'code': 200})


class ImageView(View):

    def post(self, request):
        file = request.FILES.get('avatar')
        print("file:", file)
        if file:
            file_name = file.name
            suffixName = file_name[file_name.rfind("."):]
            new_file_name = datetime.now().strftime('%Y%m%d%H%M%S') + suffixName
            file_path = str(settings.MEDIA_ROOT) + "\\userAvatar\\" + new_file_name
            print("file_path:", file_path)
            try:
                with open(file_path, 'wb') as f:
                    for chunk in file.chunks():
                        f.write(chunk)
                return JsonResponse({'code': 200, 'title': new_file_name})
            except:
                return JsonResponse({'code': 500, 'errorInfo': '上传头像失败'})


class CaptchaView(View):

    def get(self, request):
        characters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
        data = ''.join(random.sample(characters, 4))
        print("data", data)
        captcha = ImageCaptcha()
        imageData: BytesIO = captcha.generate(data)
        base64_str = base64.b64encode(imageData.getvalue()).decode()
        print(type(base64_str), base64_str)
        random_uuid = uuid.uuid4()  # 生成一个随机数
        print(random_uuid)
        cache.set(random_uuid, data, timeout=300)  # 存到redis缓存中 有效期5分钟
        return JsonResponse({'code': 200, 'base64str': 'data:image/png;base64,' + base64_str, 'uuid': random_uuid})


@method_decorator(csrf_exempt, name='dispatch')
class FileUploadView(View):
    def post(self, request):
        """
        文件上传视图 - 上传文件到知识库并返回kb_id
        """
        try:
            file = request.FILES.get('file')
            if not file:
                return JsonResponse({'code': 400, 'error': 'No file uploaded'})

            # 检查文件大小
            if file.size > 10 * 1024 * 1024:  # 10MB限制
                return JsonResponse({
                    'code': 400,
                    'error': '文件过大，请压缩文件后重试（最大10MB）'
                })

            # 检查文件类型
            allowed_extensions = ['.pdf', '.doc', '.docx', '.txt', '.md']
            file_extension = os.path.splitext(file.name)[1].lower()
            if file_extension not in allowed_extensions:
                return JsonResponse({
                    'code': 400,
                    'error': f'不支持的文件类型：{file_extension}，支持的类型：{", ".join(allowed_extensions)}'
                })

            # 保存到媒体目录
            upload_dir = os.path.join(settings.MEDIA_ROOT, 'uploads')
            os.makedirs(upload_dir, exist_ok=True)

            # 防止重名，添加时间戳
            import time
            filename = f"{int(time.time())}_{file.name}"
            file_path = os.path.join(upload_dir, filename)

            with open(file_path, 'wb+') as destination:
                for chunk in file.chunks():
                    destination.write(chunk)

            # 上传到星火知识库API
            try:
                from AI_API.ai_the_second_edtion.knowledge_base_api import use_knowledge_base_upload

                # 生成知识库ID
                kb_id = f"kb_{int(time.time())}"

                # 上传文件到知识库
                file_id = use_knowledge_base_upload(file_path, kb_id)

                return JsonResponse({
                    'code': 200,
                    'kb_id': kb_id,
                    'file_id': file_id,
                    'file_name': filename,
                    'message': '文件上传成功，已添加到知识库'
                })

            except Exception as upload_error:
                error_msg = str(upload_error)
                print(f"文件上传到知识库失败：{error_msg}")

                # 删除本地文件
                if os.path.exists(file_path):
                    os.remove(file_path)

                # 根据错误类型返回不同的错误信息
                if "auth limit" in error_msg.lower():
                    return JsonResponse({
                        'code': 500,
                        'error': 'API认证失败，可能是配额限制，请稍后再试'
                    })
                elif "文件过大" in error_msg:
                    return JsonResponse({
                        'code': 400,
                        'error': '文件过大，请压缩文件后重试'
                    })
                elif "不支持的文件类型" in error_msg:
                    return JsonResponse({
                        'code': 400,
                        'error': '不支持的文件类型，请上传PDF、Word、TXT等格式的文件'
                    })
                else:
                    return JsonResponse({
                        'code': 500,
                        'error': f'文件上传失败：{error_msg}'
                    })

        except Exception as e:
            import traceback
            error_msg = traceback.format_exc()
            print(f"文件上传视图异常：{error_msg}")
            return JsonResponse({
                'code': 500,
                'error': f'文件上传异常：{str(e)}'
            })
