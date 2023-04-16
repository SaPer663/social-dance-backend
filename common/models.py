from django.db import models


class CoreModel(models.Model):
    """Базовый класс для наследования всех моделей проекта."""

    created_at = models.DateTimeField(verbose_name='дата и время создания', auto_now_add=True, null=True, blank=True)
    modified_at = models.DateTimeField(verbose_name='дата и время изменения', auto_now=True, null=True, blank=True)

    class Meta:
        abstract = True
