from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated  
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView

from apps.testapp.serializers import (
    RegisterSerializer, 
    CustomTokenObtainPairSerializer, 
    UserSerializer,  
    LogoutSerializer  # Импортируем сериализатор для выхода
)


# Регистрация
class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            
            refresh = RefreshToken.for_user(user)
            refresh['email'] = user.email
            refresh['role'] = getattr(user, 'role', '')
            refresh['phone'] = getattr(user, 'phone', '')

            return Response({
                "message": "Пользователь успешно зарегистрирован",
                "user": UserSerializer(user).data,
                "tokens": {
                    "refresh": str(refresh),
                    "access": str(refresh.access_token),
                }
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Логин (через email + password)
class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


# Выход (инвалидация) — Валидация через сериализатор
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = LogoutSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"detail": "Успешный выход. Токен аннулирован."}, 
                status=status.HTTP_205_RESET_CONTENT
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Профиль пользователя
class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)