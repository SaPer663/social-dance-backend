from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from rest_framework.pagination import PageNumberPagination
from rest_framework.viewsets import ModelViewSet

from apps.events.filters import EventFilter
from apps.events.models import DanceStyle, Event, EventType
from apps.events.serialezers import DanceStyleSerializer, EventSerializer, EventTypeSerializer


class EventViewSet(ModelViewSet):
    """Отображение данных о мероприятии."""

    serializer_class = EventSerializer
    queryset = Event.objects.all()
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
