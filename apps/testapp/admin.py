from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ("phone", "first_name", "last_name", "role", "is_staff")
    list_filter = ("role", "is_staff", "is_active")
    search_fields = ("phone", "first_name", "last_name")

    fieldsets = (
        (None, {"fields": ("phone", "password")}),
        (
            "Личная информация",
            {"fields": ("first_name", "last_name", "email", "role")},
        ),
        (
            "Права доступа",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ),
            },
        ),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "phone",
                    "password1",
                    "password2",
                    "role",
                    "first_name",
                    "last_name",
                ),
            },
        ),
    )

    ordering = ("phone",)
