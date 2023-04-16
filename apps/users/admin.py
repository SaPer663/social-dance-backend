from django.contrib import admin
from django.contrib.auth import get_user_model

User = get_user_model()


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    """Аминка пользователя."""

    list_display = ('email', 'password', 'first_name', 'last_name', 'phone', 'city', 'school')
    search_fields = ('email', 'first_name', 'last_name', 'phone', 'city', 'school')
