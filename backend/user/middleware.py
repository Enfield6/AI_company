from django.http import HttpResponse
from django.utils.deprecation import MiddlewareMixin
from jwt import ExpiredSignatureError, InvalidTokenError, PyJWTError
from rest_framework_jwt.settings import api_settings


class JwtAuthenticationMiddleware(MiddlewareMixin):

    def process_request(self, request):
        white_list = ["/user/login", "/user/captcha"]
        path = request.path
        if path not in white_list and not path.startswith("/media"):
            print('要验证')
            token = request.META.get('HTTP_AUTHORIZATION')
            print("token:", token)

        else:
            print("不需要验证")
            return None
