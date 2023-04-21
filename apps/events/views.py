from rest_framework.viewsets import ModelViewSet

from apps.events.models import DanceStyle, Event, EventType
from apps.events.serialezers import DanceStyleSerializer, EventSerializer, EventTypeSerializer


class EventViewSet(ModelViewSet):
    """Отображение данных о мероприятии."""

    serializer_class = EventSerializer
    queryset = Event.objects.all()

    def perform_create(self, serializer):
        serializer.save(orgatizer=self.request.user)


class EventTypeViewSet(ModelViewSet):
    """Представление данных о разновиности мероприятий."""

    serializer_class = EventTypeSerializer
    queryset = EventType.objects.all()


class DanceStyleViewSet(ModelViewSet):
    """Представление данных о танцевальном направлении."""

    serializer_class = DanceStyleSerializer
    queryset = DanceStyle.objects.all()
