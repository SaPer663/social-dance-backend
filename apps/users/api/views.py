from __future__ import annotations

from django.contrib.auth import get_user_model
from django.utils.timezone import now
from djoser.compat import get_user_email
from djoser.conf import settings
from drf_spectacular.utils import OpenApiExample, extend_schema
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.users.api.serializers import UserSerializer

User = get_user_model()


@extend_schema(responses=UserSerializer, methods=['GET'])
@api_view(['GET'])
@permission_classes((IsAuthenticated,))
def user_data(request):
    """Представление данных пользователя."""
    user = request.user
    serializer = UserSerializer(user)
    return Response(serializer.data)


@extend_schema(
    request=settings.SERIALIZERS.password_reset,
    responses={
        status.HTTP_204_NO_CONTENT: None,
        status.HTTP_400_BAD_REQUEST: {'email_not_found': settings.CONSTANTS.messages.EMAIL_NOT_FOUND},
    },
    methods=['POST'],
    examples=[
        OpenApiExample('Сброс пароля', value={'email': 'example@mail.com'}, request_only=True),
        OpenApiExample(
            'Адрес почты не найден',
            status_codes=['400'],
            value={'email_not_found': settings.CONSTANTS.messages.EMAIL_NOT_FOUND},
            response_only=True,
        ),
    ],
)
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


@extend_schema(
    request=settings.SERIALIZERS.password_reset_confirm,
    responses={
        status.HTTP_204_NO_CONTENT: None,
        status.HTTP_400_BAD_REQUEST: {'invalid_token': settings.CONSTANTS.messages.INVALID_TOKEN_ERROR},
    },
    methods=['POST'],
    examples=[
        OpenApiExample(
            'Сброс пароля',
            value={'new_password': 'newpassword', 'uid': 'Nd', 'token': 'bo1s08-15eaed7e429bbae40f3a9730cdd1f82d'},
            request_only=True,
        ),
        OpenApiExample(
            'Невалидный идентификатор',
            status_codes=['400'],
            value={'invalid_uid': settings.CONSTANTS.messages.INVALID_UID_ERROR},
            response_only=True,
        ),
        OpenApiExample(
            'Невалидный токен',
            status_codes=['400'],
            value={'invalid_token': settings.CONSTANTS.messages.INVALID_TOKEN_ERROR},
            response_only=True,
        ),
    ],
)
@api_view(['POST'])
@permission_classes(settings.PERMISSIONS.password_reset_confirm)
def reset_password_confirm(request):
    """Подтверждение нового пароля."""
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
