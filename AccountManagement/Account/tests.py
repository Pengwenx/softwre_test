import pytest
import json
from Account.util import sendemail
from Account.util import Response
from django.test import RequestFactory
from Account.views import Account
from Account.models import User
from rest_framework.test import APIClient
from django.http import JsonResponse
from Account.serializers import UserSerializer, MyTokenObtainPairSerializer
from django.contrib.auth import authenticate

from AccountManagement import settings


# 测试sendemail======================================================================================================================
def test_sendemail_normal():
    # 用例1：正常情况
    code = "1234"
    destination = "1319444855@qq.com"  # 已注册邮箱
    try:
        sendemail(code, destination)
    except Exception as e:
        pytest.fail(f"Unexpected error: {e}")

def test_sendemail_code_empty():
    # 用例2：验证码为空
    code = ""
    destination = "1319444855@qq.com"  # 已注册邮箱
    with pytest.raises(Exception):
        sendemail(code, destination)

def test_sendemail_destination_empty():
    # 用例3：目标邮箱地址为空
    code = "1234"
    destination = ""
    with pytest.raises(Exception):
        sendemail(code, destination)

def test_sendemail_both_empty():
    # 用例4：验证码和目标邮箱地址都为空
    code = ""
    destination = ""
    with pytest.raises(Exception):
        sendemail(code, destination)

def test_sendemail_invalid_destination():
    # 用例5：目标邮箱地址不合法
    code = "1234"
    destination = "invalid_email"
    with pytest.raises(Exception):
        sendemail(code, destination)





# 测试Response类======================================================================================================================
def test_keys():
    response = Response()
    assert response.keys() == ('code', 'message', 'data')

def test_getitem():
    response = Response()
    assert response['code'] == 200
    assert response['message'] == "成功"
    assert response['data'] == ""

def test_OkResponse():
    response = Response.OkResponse()
    assert isinstance(response, JsonResponse)
    assert response.status_code == 200
    assert json.loads(response.content.decode('utf-8')) == {"code": 200, "message": "成功"}

def test_OkResponseData():
    response = Response.OkResponseData("test data")
    assert isinstance(response, JsonResponse)
    assert response.status_code == 200
    assert json.loads(response.content.decode('utf-8')) == {"code": 200, "message": "成功", "data": "test data"}

def test_OkResponseMessage():
    response = Response.OkResponseMessage("test message")
    assert isinstance(response, JsonResponse)
    assert response.status_code == 200
    assert response.content.decode('utf-8') == '{"code": 200, "message": "test message"}'

def test_ErrorResponse():
    response = Response.ErrorResponse(400, "test error")
    assert isinstance(response, JsonResponse)
    assert response.status_code == 400
    assert response.content.decode('utf-8') == '{"code": 400, "message": "test error"}'






# 每个单独运行的代码都要用fixture修饰
# 测试环境构建
@pytest.fixture
def account():
    return Account()

@pytest.fixture
def factory():
    return RequestFactory()

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def test_user():
    # 创建一个测试用户
    return User.objects.create(email='2152054@tongji.edu.cn')

@pytest.fixture
def create_user():
    return User.objects.create(username='1319444855@qq.com', password='1319444855')


# 测试Account.sendCode===============================================================================================================
@pytest.mark.django_db
def test_sendCode_success(account, factory, client, test_user):
    # 创建一个POST请求
    data = {'email': '1319444855@qq.com'}
    response = client.post('/account/sendCode', data, format='json')
    assert response.status_code == 200
    assert response.json() == {'code': 200,'message': '验证码已发送，请检查您的邮箱'}

@pytest.mark.django_db
def test_sendCode_no_body(account, factory, client, test_user):
    response = client.post('/account/sendCode')
    assert response.status_code == 400
    assert response.json() == {'code': 400,'message': '请求体不能为空'}

@pytest.mark.django_db
def test_sendCode_no_email(account, factory, client, test_user):
    response = client.post('/account/sendCode', {}, format='json')
    assert response.status_code == 400
    assert response.json() == {'code': 400,'message': '邮箱不能为空'}

@pytest.mark.django_db
def test_sendCode_email_registered(account, factory, client, test_user):
    data = {'email': '2152054@tongji.edu.cn'}
    response = client.post('/account/sendCode', data, format='json')
    assert response.status_code == 400
    assert response.json() == {'code': 400,'message': '该邮箱已经注册'}


    from rest_framework.test import APIClient
# @pytest.fixture
# def api_client():
#     return APIClient()
#
# # 测试 serializers.py
# def test_UserSerializer(create_user):
#     serializer = UserSerializer(instance=create_user)
#     assert serializer.data is not None
#
# def test_MyTokenObtainPairSerializer_get_token(create_user):
#     token = MyTokenObtainPairSerializer.get_token(create_user)
#     assert token['username'] == '1319444855@qq.com'
#
# from unittest.mock import patch
# @pytest.mark.django_db
# def test_MyTokenObtainPairSerializer_validate(create_user):
#     serializer = MyTokenObtainPairSerializer()  # 创建一个MyTokenObtainPairSerializer的实例
#
#     attrs = {'username': '1319444855@qq.com', 'password': '1319444855'}
#     response = serializer.validate(attrs)
#
#     # 检查'authentication'的值是否为True
#     assert response['authentication'] == True
#
# @pytest.mark.django_db
# def test_MyTokenObtainPairSerializer_validate_fail(create_user):
#     # 使用patch装饰器来模拟authenticate函数的行为
#     with patch('django.contrib.auth.authenticate') as mock_authenticate:
#         # 设置authenticate函数的返回值为None，模拟认证失败的情况
#         mock_authenticate.return_value = None
#
#         serializer = MyTokenObtainPairSerializer()  # 创建一个MyTokenObtainPairSerializer的实例
#         attrs = {'username': 'wrong_username', 'password': 'wrong_password'}
#         response = serializer.validate(attrs)
#
#         # 检查'authentication'的值是否为False
#         assert response['authentication'] == False
#
#
# def test_MyTokenObtainPairView(create_user, create_token, api_client):
#     api_client.credentials(HTTP_AUTHORIZATION='Bearer ' + create_token)
#     response = api_client.get('/api/user')
#     assert response.status_code == 200


# 测试用户权限部分=====================================================================================================================
@pytest.fixture
def super_user():
    return User.objects.create_superuser('test', '1319444855@qq.com', '1319444855')

# @pytest.fixture
# def normal_user():
#     return User.objects.create_user('test2', '1664524275@qq.com', '1319444855')

# @pytest.mark.django_db
# def test_updatePermission(api_client, super_user):
#     api_client.force_authenticate(user=super_user)
#     response = api_client.post('/account/super/updatePermission', {'username1': {'system_access_a': True, 'system_access_b': False}}, format='json')
#     assert response.status_code == 200
#
# @pytest.mark.django_db
# def test_getAllPermissions(api_client, super_user):
#     api_client.force_authenticate(user=super_user)
#     response = api_client.get('/account/super/getAllPermissions')
#     assert response.status_code == 200


from django.contrib.auth import get_user_model
from rest_framework.test import APIClient, APITestCase
from django.urls import reverse

class TestSuperPermission(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = get_user_model().objects.create_user(username='username1', password='testpass123')
        self.super_user = get_user_model().objects.create_superuser(username='superuser', password='testpass123')
        self.client.force_authenticate(user=self.super_user)

    def test_updatePermission(self):
        response = self.client.post(reverse('account:updatePermission'), {'username1': {'system_access_a': True, 'system_access_b': False}}, format='json')
        self.assertEqual(response.status_code, 200)

    def test_getAllPermissions(self):
        response = self.client.get(reverse('account:getAllPermissions'))
        self.assertEqual(response.status_code, 200)




@pytest.mark.django_db
def test_getPermissions(api_client, normal_user):
    api_client.force_authenticate(user=normal_user)
    response = api_client.get('/account/custom/getPermissions')
    assert response.status_code == 200



from django.test import TestCase, Client
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from Account.views import SuperPermission

class TestSuperPermission(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='2152054@tongji.edu.cn', password='1319444855')
        self.super_permission = SuperPermission.create(user=self.user)

    def test_updatePermission(self):
        self.client.login(username='2152054@tongji.edu.cn', password='1319444855')
        response = self.client.post('/account/super/updatePermission', {'username1': {'system_access_a': True, 'system_access_b': False}})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'username1': {'system_access_a': True, 'system_access_b': False}})

    def test_getAllPermissions(self):
        self.client.login(username='2152054@tongji.edu.cn', password='1319444855')
        response = self.client.get('/account/super/getAllPermissions')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'testuser': {'is_superuser': False, 'access_system_a': False, 'access_system_b': False, 'access_system_c': False, 'access_system_d': False, 'access_system_e': False, 'access_system_f': False, 'access_system_g': False}})


















# 下面是 serializers.py 的集成测试=====================================================================================================

import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken

from Account.serializers import MyTokenObtainPairView

User = get_user_model()

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def create_user(db):
    return User.objects.create_user(username='1319444855@qq.com', password='1319444855')

@pytest.fixture
def create_token(create_user):
    refresh = RefreshToken.for_user(create_user)
    return str(refresh.access_token)





# 登录接口测试（集成测试）==============================================================================================================
import jwt
@pytest.mark.django_db
def test_token_obtain_pair(api_client, create_user):
    response = api_client.post('/account/login', {'username': '1319444855@qq.com', 'password': '1319444855'})
    assert response.status_code == 200
    assert 'token' in response.data

    # Decode the token and check the username
    token = response.data['token']
    decoded_token = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
    assert decoded_token['username'] == create_user.username


@pytest.mark.django_db
def test_token_obtain_pair_invalid_credentials(api_client):
    response = api_client.post('/account/login', {'username': 'wronguser', 'password': 'wrongpass'})
    assert response.status_code == 400
    assert 'token' not in response.data



# 测试 serializers.py中的每个方法======================================================================================================

import pytest
from django.test import TestCase
from rest_framework.test import APIClient
from Account.models import User
from Account.serializers import MyTokenObtainPairSerializer

class TestMyTokenObtainPairSerializer(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='1319444855@qq.com', password='1319444855')
        self.token_obtain_pair_serializer = MyTokenObtainPairSerializer(data={'username': '1319444855@qq.com', 'password': '1319444855'})

    def test_get_token(self):
        token = self.token_obtain_pair_serializer.get_token(self.user)
        assert token['username'] == '1319444855@qq.com'

    # 测试解码后token是否包含需要的字段
    def test_validate(self):
        self.token_obtain_pair_serializer.is_valid()
        validated_data = self.token_obtain_pair_serializer.validate({'username': '1319444855@qq.com', 'password': '1319444855'})

        assert validated_data['authentication'] == True
        assert 'token' in validated_data

        # Decode the token
        decoded_token = jwt.decode(validated_data['token'], options={"verify_signature": False})

        # Check the decoded token
        assert decoded_token['username'] == '1319444855@qq.com'

    # 测试用户名错误的情况
    def test_validate_wrong_username(self):
        with pytest.raises(Exception):
            self.token_obtain_pair_serializer.validate({'username': 'wrong@qq.com', 'password': '1319444855'})

    # 测试密码错误的情况
    def test_validate_wrong_password(self):
        with pytest.raises(Exception):
            self.token_obtain_pair_serializer.validate({'username': '1319444855@qq.com', 'password': 'wrong'})

    # 测试用户名和密码都为空的情况
    def test_validate_empty_username_password(self):
        with pytest.raises(Exception):
            self.token_obtain_pair_serializer.validate({'username': '', 'password': ''})

# @pytest.mark.django_db
# def test_my_token_obtain_pair_view():
#     client = APIClient()
#     response = client.post('/account/login', {'username': 'testuser', 'password': 'testpass'})
#     assert response.status_code == 200
#     assert 'authentication' in response.data
#     assert response.data['authentication'] == True
#     assert 'token' in response.data
