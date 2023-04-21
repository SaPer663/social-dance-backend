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
        'is_active',
    )
    inlines = (EventDanceStyleInline,)
    search_fields = ('email', 'first_name', 'last_name', 'phone', 'city', 'school')
