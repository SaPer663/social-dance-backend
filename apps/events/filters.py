from django.contrib.auth import get_user_model
from django_filters.rest_framework import CharFilter, FilterSet, filters

from apps.events.models import Event

User = get_user_model()


class EventFilter(FilterSet):
    """Фильтры мероприятий."""

    city = CharFilter(lookup_expr='iexact')
    organizer = filters.ModelChoiceFilter(queryset=User.objects.all())

    class Meta:
        model = Event
        fields = ('city', 'organizer')
