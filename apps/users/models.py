from django.contrib.auth.models import AbstractUser
from django.db import models

from common.models import CoreModel


class School(CoreModel):
    """Модель данных школы танцев."""

    name = models.CharField('название', max_length=255, null=True, blank=True)

    class Meta:
        ordering = ('name',)
        verbose_name = 'Школа'
        verbose_name_plural = 'Школы'

    def __str__(self) -> str:
        return self.name


class User(AbstractUser):
    """Модель пользователя портала."""

    email = models.EmailField('Адрес электронной почты', max_length=255)
    phone = models.CharField('Телефон', max_length=12)
    city = models.CharField('Город', max_length=255)
    school = school = models.ForeignKey(
        School, on_delete=models.SET_NULL, related_name='organizers', verbose_name='школа', null=True, blank=True
    )
