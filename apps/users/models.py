from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Модель пользователя портала."""

    email = models.EmailField('Адрес электронной почты', max_length=255)
    phone = models.CharField('Телефон', max_length=12)
    city = models.CharField('Город', max_length=255)
    school = models.CharField('Школа', max_length=255, null=True, blank=True)
