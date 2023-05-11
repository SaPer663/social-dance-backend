from __future__ import annotations

from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from djoser import utils
from djoser.conf import settings
from djoser.serializers import PasswordSerializer
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """Сериализатор данных пользователя."""

    school = serializers.SlugRelatedField(slug_field='name', read_only=True)

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'phone', 'city', 'school')


class CustomUidAndTokenSerializer(serializers.Serializer):
    """
    Переделанный сериализатор идентификаторо и токена пользователя.
    Отличается от `djoser.serializators.UidAndTokenSerializer` только прямым вызовом `default_token_generator`,
    а не через `context['view']`.
    """

    uid = serializers.CharField()
    token = serializers.CharField()

    default_error_messages = {
        'invalid_token': settings.CONSTANTS.messages.INVALID_TOKEN_ERROR,
        'invalid_uid': settings.CONSTANTS.messages.INVALID_UID_ERROR,
    }

    def validate(self, attrs):
        validated_data = super().validate(attrs)
        try:
            uid = utils.decode_uid(self.initial_data.get('uid', ''))
            self.user = User.objects.get(pk=uid)
        except (User.DoesNotExist, ValueError, TypeError, OverflowError):
            key_error = 'invalid_uid'
            raise ValidationError({'uid': [self.error_messages[key_error]]}, code=key_error)

        is_token_valid = default_token_generator.check_token(self.user, self.initial_data.get('token', ''))
        if is_token_valid:
            return validated_data
        else:
            key_error = 'invalid_token'
            raise ValidationError({'token': [self.error_messages[key_error]]}, code=key_error)


class PasswordResetConfirmSerializer(CustomUidAndTokenSerializer, PasswordSerializer):
    pass
