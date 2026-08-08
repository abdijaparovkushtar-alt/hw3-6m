from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from apps.testapp.views import (
    RegisterView, 
    CustomTokenObtainPairView, 
    LogoutView, 
    UserProfileView  # Импортировали профиль
)

router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),
    # 1. Регистрация
    path('register/', RegisterView.as_view(), name='register'),
    # 2. Логин (Получение пары токенов)
    path('login/', CustomTokenObtainPairView.as_view(), name='login'),
    # 3. Обновление access-токена
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # 4. Выход (Инвалидация)
    path('logout/', LogoutView.as_view(), name='logout'),
    # 5. Профиль пользователя (Пункт 6 задания)
    path('profile/', UserProfileView.as_view(), name='profile'),
]