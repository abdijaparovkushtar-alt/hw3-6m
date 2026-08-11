from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from apps.testapp.models import CustomUser

# 1. Сериализатор для профиля
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ('id', 'email', 'username', 'phone', 'role', 'avatar')


# 2. Сериализатор регистрации
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    password2 = serializers.CharField(write_only=True, min_length=6) 

    class Meta:
        model = CustomUser
        fields = ('email', 'username', 'phone', 'role', 'password', 'password2', 'avatar')

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError({"password": "Пароли не совпадают."})
        return data

    def create(self, validated_data):
        validated_data.pop('password2')  
        password = validated_data.pop('password')
        return CustomUser.objects.create_user(password=password, **validated_data)


# 3. Сериализатор логина (Кастомный Payload)
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['email'] = user.email
        token['role'] = getattr(user, 'role', '')
        token['phone'] = getattr(user, 'phone', '')
        return token

    def validate(self, attrs):
        data = super().validate(attrs)
        data['user'] = UserSerializer(self.user).data
        return data


# 4. Сериализатор выхода (Валидация через сериализатор)
class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate(self, attrs):
        self.token = attrs['refresh']
        request = self.context.get('request')

        try:
            self.token_obj = RefreshToken(self.token)
        except TokenError:
            raise serializers.ValidationError({"refresh": "Токен недействителен или уже находится в блэклисте."})

        if request and request.user.is_authenticated:
            token_user_id = str(self.token_obj.payload.get('user_id'))
            request_user_id = str(request.user.id)
            if token_user_id != request_user_id:
                raise serializers.ValidationError({
                    "refresh": "Токен не принадлежит текущему пользователю."
                })

        return attrs

    def save(self, **kwargs):
        self.token_obj.blacklist()