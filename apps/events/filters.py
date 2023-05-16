from django.contrib.auth import get_user_model
from django_filters.rest_framework import (
    CharFilter,
    DateFilter,
    FilterSet,
    ModelChoiceFilter,
    ModelMultipleChoiceFilter,
)

from apps.events.models import DanceStyle, Event

User = get_user_model()


class EventFilter(FilterSet):
    """Фильтры мероприятий."""

    city = CharFilter(lookup_expr='iexact')
    organizer = ModelChoiceFilter(queryset=User.objects.all())
    dance_styles = ModelMultipleChoiceFilter(
        lookup_expr='icontains',
        field_name='dance_styles__name',
        queryset=DanceStyle.objects.all(),
        to_field_name='name',
    )
    start_date = DateFilter(field_name='start_date', lookup_expr='gte')
    end_date = DateFilter(field_name='end_date', lookup_expr='lte')

    class Meta:
        model = Event
        fields = ('city', 'organizer', 'event_type', 'dance_styles', 'start_date', 'end_date')
