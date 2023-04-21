from django.contrib.auth import get_user_model
from rest_framework import serializers

from apps.events.models import DanceStyle, Event, EventType

User = get_user_model()


# class EventDanceStyleSerializer(serializers.ModelSerializer):
class DanceStyleSerializer(serializers.ModelSerializer):
    """Сериализатор данных танцевальных направлений."""

    class Meta:
        model = DanceStyle
        fields = ('name',)


class EventSerializer(serializers.ModelSerializer):
    """Сериализатор данных о мероприятии."""

    event_type = serializers.SlugRelatedField(slug_field='name', queryset=EventType.objects)
    organizer = serializers.ReadOnlyField(source='organizer.school.name')
    dance_styles = DanceStyleSerializer(many=True, read_only=True)

    class Meta:
        model = Event
        fields = (
            'event_type',
            'dance_styles',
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
            'start_date',
            'start_time',
            'end_date',
            'end_time',
        )


class EventTypeSerializer(serializers.ModelSerializer):
    """Сериализатор данных разновидности мероприятий."""

    class Meta:
        model = EventType
        fields = ('name',)
