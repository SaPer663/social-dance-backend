from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _

from apps.users.form import CustomUserCreationForm
from apps.users.models import School

User = get_user_model()


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Админка пользователя."""

    add_form = CustomUserCreationForm
    list_display = ('email', 'first_name', 'last_name', 'phone', 'city', 'school')
    search_fields = ('email', 'first_name', 'last_name', 'phone', 'city', 'school__name')
    list_filter = ('first_name', 'last_name', 'city', 'school')
    fieldsets = (
        (None, {'fields': ('username', 'password', 'first_name', 'last_name', 'email', 'phone', 'city', 'school')}),
        (_('Permissions'), {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        (_('Important dates'), {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = ((None, {'classes': ('wide',), 'fields': ('username', 'password1', 'password2')}),)


@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    """Админка школы танцев."""

    list_display = ('name',)
    search_fields = ('name',)
