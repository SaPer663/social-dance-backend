from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.core.mail import send_mail
from django.db import models
from django.utils import timezone

from apps.users.managers import UserManager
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


class User(AbstractBaseUser, PermissionsMixin):
    """Модель пользователя портала."""

    first_name = models.CharField('имя', max_length=150, null=True, blank=True)
    last_name = models.CharField('фамилия', max_length=150, null=True, blank=True)
    email = models.EmailField('Адрес электронной почты', unique=True, max_length=255, db_index=True)
    phone = models.CharField(
        'Телефон', max_length=12, help_text='Телефон в формате +79876543210', null=True, blank=True
    )
    city = models.CharField(
        'Город', max_length=255, help_text='Город проживания в формате: Москва', null=True, blank=True
    )
    school = school = models.ForeignKey(
        School,
        on_delete=models.SET_NULL,
        related_name='users',
        verbose_name='школа',
        null=True,
        blank=True,
        help_text='Школа, интересы которой представляет пользователь',
    )
    is_staff = models.BooleanField(
        'администратор',
        default=False,
        help_text='Отметьте, если пользователь может входить в административную часть сайта.',
    )
    is_active = models.BooleanField(
        'активный',
        default=True,
        help_text=(
            'Отметьте, если пользователь должен считаться активным. '
            'Уберите эту отметку вместо удаления учётной записи.'
        ),
    )
    date_joined = models.DateTimeField('дата регистрации', default=timezone.now)

    objects = UserManager()

    USERNAME_FIELD = 'email'

    class Meta:
        ordering = ('pk',)
        verbose_name = 'пользователь'
        verbose_name_plural = 'пользователи'

    def __str__(self) -> str:
        return self.email

    def clean(self):
        super().clean()
        self.email = self.__class__.objects.normalize_email(self.email)

    def get_full_name(self):
        """Возвращает имя и фамилию пользователя."""
        full_name = f'{self.first_name} {self.last_name}'
        return full_name.strip()

    def email_user(self, subject, message, from_email=None, **kwargs):
        """Отправляет электронное письмо пользователю."""
        send_mail(subject, message, from_email, [self.email], **kwargs)
