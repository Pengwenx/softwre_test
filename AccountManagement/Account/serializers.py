from django.contrib.auth import authenticate
from django.http import JsonResponse
from rest_framework import serializers
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from Account.models import User
from Account.util import Response


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'


class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super(MyTokenObtainPairSerializer, cls).get_token(user)

        # Add custom claims
        token['username'] = user.username
        token['access_system_a'] = user.access_system_a
        token['access_system_b'] = user.access_system_a
        token['access_system_c'] = user.access_system_b
        token['access_system_d'] = user.access_system_c
        token['access_system_e'] = user.access_system_e
        token['access_system_f'] = user.access_system_f
        token['access_system_g'] = user.access_system_g

        return token

    # 修改前代码！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！
    # def validate(self, attrs):
    #     # print(attrs)
    #     # print(self)
    #     user = authenticate(username=attrs.get('username'), password=attrs.get('password'))
    #     authentication = False
    #     response_data={}
    #     if user is not  None:
    #         authentication=True
    #         data = super().validate(attrs)
    #         response_data['token'] = data["access"]
    #     else:
    #         authentication= False
    #
    #     response_data["authentication"]=authentication
    #
    #     # 添加额外的返回信息
    #     # data['username'] = self.user.username
    #     return response_data
    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')

        if not username or not password:
            raise serializers.ValidationError('Username and password are required')

        user = authenticate(username=username, password=password)
        if user is None:
            raise serializers.ValidationError('Invalid username or password')

        authentication = True
        data = super().validate(attrs)
        response_data = {
            'token': data["access"],
            'authentication': authentication,
        }

        return response_data

# 视图类关联新定义的序列化器
class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer