from django.contrib.auth import get_user_model
from django.db import models

from common.models import CoreModel

User = get_user_model()


class EventType(CoreModel):
    """Модель данных о разновидности(фестиваль, соревнование и т.д.) мереоприятия."""

    name = models.CharField('название', max_length=255, null=True, blank=True)

    class Meta:
        ordering = ('name',)
        verbose_name = 'Тип события'
        verbose_name_plural = 'Типы событий'

    def __str__(self) -> str:
        return self.name


class EventDanceStyle(CoreModel):
    """Связующая модель между мероприятием и направление танцев на мереоприятии."""

    event = models.ForeignKey(
        'Event', on_delete=models.CASCADE, related_name='event_dance_styles', verbose_name='событие'
    )
    dance_style = models.ForeignKey(
        'DanceStyle',
        on_delete=models.CASCADE,
        related_name='event_dance_styles',
        verbose_name='танцевальное направление',
    )

    class Meta:
        ordering = ('-created_at',)
        verbose_name = 'Танцевальные направления на мероприятии'
        verbose_name_plural = 'Танцевальные направления на мероприятиях'

    def __str__(self) -> str:
        return f'{self.event.title} - {self.dance_style.name}'


class DanceStyle(CoreModel):
    """Модель данных о танцевальном направлении."""

    name = models.CharField('название', max_length=255)

    class Meta:
        ordering = ('name',)
        verbose_name = 'Танцевальное направление'
        verbose_name_plural = 'Танцевальные направления'

    def __str__(self) -> str:
        return self.name


class EventDateTime(CoreModel):
    """Модель данных о дате и времени танцевального мероприятия."""

    start_date = models.DateField('дата начала', blank=True, null=True)
    start_time = models.TimeField('время начала', blank=True, null=True)
    end_date = models.DateField('дата окончания', blank=True, null=True)
    end_time = models.TimeField('время окончания', blank=True, null=True)

    class Meta:
        ordering = ('start_date',)
        verbose_name = 'Дата и время мероприятия'
        verbose_name_plural = 'Дата и время мероприятий'

    def __str__(self) -> str:
        return f'{self.start_date}'


class Event(CoreModel):
    """Модель данных о танцевальном событии."""

    event_type = models.ForeignKey(
        EventType, on_delete=models.CASCADE, related_name='events', verbose_name='тип мероприятия'
    )
    dance_styles = models.ManyToManyField(
        to=DanceStyle, through=EventDanceStyle, related_name='events', verbose_name='Танцевальные направления'
    )
    organizer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='events', verbose_name='организатор')
    title = models.CharField('название', max_length=255)
    description = models.TextField('описание')
    city = models.CharField('город', max_length=150)
    address = models.CharField('адрес', max_length=255, blank=True, null=True)
    place_name = models.CharField('место проведения', max_length=255, blank=True, null=True)
    contact_phone = models.CharField('телефон', max_length=12, blank=True, null=True)
    contact_url = models.URLField('ссылка для контакта', blank=True, null=True)
    event_url = models.URLField('ссылка для мероприятие', blank=True, null=True)
    is_published = models.BooleanField('опубликованное', default=False)
    is_active = models.BooleanField('активное', default=True)
    banner = models.ImageField('баннер', upload_to='events/', blank=True, null=True)
    event_date_time = models.ForeignKey(
        EventDateTime, on_delete=models.CASCADE, related_name='events', verbose_name='дата и время мероприятия'
    )

    class Meta:
        ordering = ('-created_at',)
        verbose_name = 'Танцевальное мероприятие'
        verbose_name_plural = 'Танцевальные мероприятия'

    def __str__(self) -> str:
        return self.event_type.name
