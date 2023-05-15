from django.contrib.auth import get_user_model
from django_filters.rest_framework import CharFilter, FilterSet, filters

from apps.events.models import DanceStyle, Event

User = get_user_model()


class EventFilter(FilterSet):
    """Фильтры мероприятий."""

    city = CharFilter(lookup_expr='iexact')
    organizer = filters.ModelChoiceFilter(queryset=User.objects.all())
    dance_styles = filters.ModelMultipleChoiceFilter(
        lookup_expr='icontains',
        field_name='dance_styles__name',
        queryset=DanceStyle.objects.all(),
        to_field_name='name',
    )

    class Meta:
        model = Event
        fields = ('city', 'organizer', 'event_type', 'dance_styles')
