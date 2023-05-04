from django.contrib import admin

from apps.events.models import DanceStyle, Event, EventDanceStyle, EventType


@admin.register(EventType)
class EventTypeAdmin(admin.ModelAdmin):
    """Админка модели разновидность мероприятия."""

    list_display = ('name',)


@admin.register(DanceStyle)
class DanceStyleAdmin(admin.ModelAdmin):
    """Админка модели танцевальное направление."""

    list_display = ('name',)


class EventDanceStyleInline(admin.TabularInline):
    """Направления танцев на мероприятии."""

    model = EventDanceStyle
    extra = 1


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    """Админка модели мероприятий."""

    list_display = (
        'event_type',
        'organizer',
        'title',
        'description',
        'city',
        'address',
        'place_name',
        'contact_phone',
        'contact_url',
        'event_url',
        'is_published',
        'banner',
    )
    fieldsets = (
        (None, {'fields': ('banner', 'event_type', 'title', 'description')}),
        ('Дата и время проведения', {'fields': (('start_date', 'end_date'), ('start_time', 'end_time'))}),
        ('Место проведения', {'fields': ('city', 'address', 'place_name')}),
        ('Контакты', {'fields': ('contact_phone', 'contact_url', 'event_url')}),
        (None, {'fields': ('organizer', 'is_published')}),
    )
    inlines = (EventDanceStyleInline,)
    search_fields = ('email', 'first_name', 'last_name', 'phone', 'city', 'school')
    exclude = ('dance_styles',)

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.filter(is_active=True)
