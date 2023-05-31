from django.conf import settings
from django_filters.rest_framework import DjangoFilterBackend
from djoser.email import PasswordResetEmail as DjoserPasswordResetEmail
from rest_framework import filters
from rest_framework.pagination import PageNumberPagination
from rest_framework.viewsets import ModelViewSet

from apps.events.filters import EventFilter
from apps.events.models import DanceStyle, Event, EventType
from apps.events.serialezers import DanceStyleSerializer, EventSerializer, EventTypeSerializer


class EventViewSet(ModelViewSet):
    """Отображение данных о мероприятии."""

    serializer_class = EventSerializer
    queryset = Event.objects.filter(is_active=True)
    filter_backends = (DjangoFilterBackend, filters.SearchFilter)
    filterset_class = EventFilter
    pagination_class = PageNumberPagination
    search_fields = ('city',)

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)


class EventTypeViewSet(ModelViewSet):
    """Представление данных о разновиности мероприятий."""

    serializer_class = EventTypeSerializer
    queryset = EventType.objects.all()


class DanceStyleViewSet(ModelViewSet):
    """Представление данных о танцевальном направлении."""

    serializer_class = DanceStyleSerializer
    queryset = DanceStyle.objects.all()


class PasswordResetEmail(DjoserPasswordResetEmail):
    template_name = 'email/password_reset.html'

    def get_context_data(self):
        context = super().get_context_data()
        context['default_email'] = settings.DEFAULT_FROM_EMAIL
        return context
