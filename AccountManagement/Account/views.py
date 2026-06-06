import json

from django.forms import model_to_dict
from django.http import JsonResponse
from django.utils.crypto import get_random_string
from django.views.decorators.csrf import csrf_exempt
# from rest_framework.authentication import TokenAuthentication
from rest_framework.decorators import action
from rest_framework.permissions import *
from rest_framework.viewsets import GenericViewSet

from AccountManagement.permission import *
from Account.models import User
from Account.serializers import UserSerializer
# from rest_framework.authtoken.models import Token

from Account.util import sendemail
from Account.util import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from AccountManagement.swagger import CustomSwaggerAutoSchema

# 存储邮箱和验证码的字典
validate_data = {}


class Account(GenericViewSet):
    serializer_class = UserSerializer
    queryset = User.objects.all()
    authentication_classes = []
    permission_classes = []

    swagger_tags = ["Account"]

    sendCode_body = openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=['email'],
        properties={
            'email': openapi.Schema(type=openapi.TYPE_STRING, description='邮箱'),
        }
    )
    @csrf_exempt
    @swagger_auto_schema(
        method='POST',
        request_body=sendCode_body,
        operation_description="POST /account/sendCode")
    @action(methods=['POST'], detail=False)
    def sendCode(self, request):
        # =====================================
        # 这块是原本没有的代码，因为测试出的bug，防止请求体为空的bug
        if not request.body:
            return Response.ErrorResponse(400, '请求体不能为空')
        # =====================================

        # postman测试用raw
        data = json.loads(request.body)
        email = data.get('email')


        # ======================================
        # 这块是原本没有的代码，因为测试出的bug
        if email is None:
            return Response.ErrorResponse(400,'邮箱不能为空')
        # ======================================


        # 检查邮箱是否已被注册
        if User.objects.filter(email=email).exists():
            return Response.ErrorResponse(400, '该邮箱已经注册')

        # 生成验证码并发送
        code = get_random_string(length=4, allowed_chars='0123456789')
        sendemail(code, email)  # 出错点
        validate_data[email] = code
        return Response.OkResponseMessage('验证码已发送，请检查您的邮箱')


    validate_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=['email', 'password','code'],
        properties={
            'email': openapi.Schema(type=openapi.TYPE_STRING,  description='邮箱'),
            'password': openapi.Schema(type=openapi.TYPE_STRING, description='密码'),
            'code': openapi.Schema(type=openapi.TYPE_STRING, description='验证码'),
        }
    )
    @csrf_exempt
    @swagger_auto_schema(
        method='POST',
        request_body=validate_body,
        operation_description="POST /account/validate")
    @action(methods=['POST'], detail=False)
    def validate(self, request):
        data = json.loads(request.body)
        email = data.get('email')
        password = data.get('password')
        code = data.get('code')
        # 检查验证码
        if email in validate_data and validate_data[email] == code:
            # 创建新用户
            user = User.objects.create_user(username=email, email=email, password=password)
            user.save()
            return Response.OkResponseMessage( '注册成功')

        return Response.ErrorResponse(400,'验证码错误或已过期')

    getSubsysUser_sysname = openapi.Parameter('sysname', openapi.IN_QUERY, description="system name", type=openapi.TYPE_STRING)
    @csrf_exempt
    @swagger_auto_schema(
        method='GET',
        manual_parameters=[getSubsysUser_sysname],
        operation_description="GET /account/getSubsysUser")
    @action(methods=['GET'], detail=False)
    def getSubsysUser(self, request):
        sysIndex=request.GET.get('sysname')
        # print(sysIndex)
        # return QuerySet object
        userQuerySet=User.objects.filter(**{"access_system_"+sysIndex: True}).values("email")
        userDict = {"email": []}
        for entry in userQuerySet:
            userDict["email"].append(entry['email'])
        # userDict=[entry for entry in userQuerySet]  # converts ValuesQuerySet into Python list
        # print(userDict)

        return Response.OkResponseData(userDict)


class SuperPermission(GenericViewSet):
    serializer_class = UserSerializer
    queryset = User.objects.all()
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated, IsSuperUser]

    swagger_tags = ["SuperPermission"]

    updatePermission_body = openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'username1': openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    'system_access_a': openapi.Schema(type=openapi.TYPE_BOOLEAN),
                    'system_access_b': openapi.Schema(type=openapi.TYPE_BOOLEAN),
                }
            ),
            'username2': openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    'system_access_c': openapi.Schema(type=openapi.TYPE_BOOLEAN),
                    'system_access_d': openapi.Schema(type=openapi.TYPE_BOOLEAN),
                    'system_access_e': openapi.Schema(type=openapi.TYPE_BOOLEAN),
                }
            )
        }
    )
    @csrf_exempt
    @swagger_auto_schema(
        method='POST',
        request_body=updatePermission_body,
        operation_description="POST /account/super/updatePermission")
    @action(methods=['POST'], detail=False)
    def updatePermission(self, request):
        users = json.loads(request.body)
        print(users)
        for username, permissions in users.items():
            old_user = User.objects.get_by_natural_key(username)
            # permissions=user.get('permissions')
            for permission, value in permissions.items():
                setattr(old_user, permission, value)
            old_user.save()

        return Response.OkResponse()

    @csrf_exempt
    @swagger_auto_schema(
        method='GET',
        manual_parameters=[],
        operation_description="GET /account/super/getAllPermissions")
    @action(methods=['GET'], detail=False)
    def getAllPermissions(self, request):
        users = User.objects.all()
        users_dict = {}
        for user in users:
            users_dict[user.username] = {}
            user_dict = users_dict[user.username]
            temp = model_to_dict(user)
            user_dict['is_superuser'] = temp['is_superuser']
            user_dict['access_system_a'] = temp['access_system_a']
            user_dict['access_system_b'] = temp['access_system_b']
            user_dict['access_system_c'] = temp['access_system_c']
            user_dict['access_system_d'] = temp['access_system_d']
            user_dict['access_system_e'] = temp['access_system_e']
            user_dict['access_system_f'] = temp['access_system_f']
            user_dict['access_system_g'] = temp['access_system_g']

        return Response.OkResponseData(users_dict)



class CustomPermission(GenericViewSet):
    serializer_class = UserSerializer
    queryset = User.objects.all()
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    swagger_tags = ["CustomPermission"]

    @csrf_exempt
    @swagger_auto_schema(
        method='GET',
        manual_parameters=[],
        operation_description="GET /account/getPermissions")
    @action(methods=['GET'], detail=False)
    def getPermissions(self, request):
        print(request.user)
        user=User.objects.get_by_natural_key(request.user)
        temp = model_to_dict(user)
        permission_dict = {}
        permission_dict['is_superuser'] = temp['is_superuser']
        permission_dict['access_system_a'] = temp['access_system_a']
        permission_dict['access_system_b'] = temp['access_system_b']
        permission_dict['access_system_c'] = temp['access_system_c']
        permission_dict['access_system_d'] = temp['access_system_d']
        permission_dict['access_system_e'] = temp['access_system_e']
        permission_dict['access_system_f'] = temp['access_system_f']
        permission_dict['access_system_g'] = temp['access_system_g']
        return Response.OkResponseData(permission_dict)



