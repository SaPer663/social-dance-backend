from __future__ import annotations

from django.contrib.auth import get_user_model
from django.utils.timezone import now
from djoser.compat import get_user_email
from djoser.conf import settings
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.users.api.serializers import UserSerializer

User = get_user_model()


@api_view(['GET'])
@permission_classes((IsAuthenticated,))
def user_data(request):
    """Представление данных пользователя."""
    user = request.user
    serializer = UserSerializer(user)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes(settings.PERMISSIONS.password_reset)
def reset_password(request):
    """Сброс пароля."""
    serializer = settings.SERIALIZERS.password_reset(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.get_user()

    if user:
        context = {'user': user}
        to = [get_user_email(user)]
        settings.EMAIL.password_reset(request, context).send(to)

    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['POST'])
@permission_classes(settings.PERMISSIONS.password_reset_confirm)
def reset_password_confirm(request):
    serializer = settings.SERIALIZERS.password_reset_confirm(data=request.data, context={'request': request})
    if settings.PASSWORD_RESET_CONFIRM_RETYPE:
        serializer = settings.SERIALIZERS.password_reset_confirm_retype(data=request.data, context={'request': request})
    serializer.is_valid(raise_exception=True)
    serializer.user.set_password(serializer.data['new_password'])
    if hasattr(serializer.user, 'last_login'):
        serializer.user.last_login = now()
    serializer.user.save()

    if settings.PASSWORD_CHANGED_EMAIL_CONFIRMATION:
        context = {'user': serializer.user}
        to = [get_user_email(serializer.user)]
        settings.EMAIL.password_changed_confirmation(request, context).send(to)
    return Response(status=status.HTTP_204_NO_CONTENT)
