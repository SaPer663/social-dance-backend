from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from drf_extra_fields.fields import Base64ImageField
from rest_framework import serializers

from apps.events.models import DanceStyle, Event, EventDanceStyle, EventType

User = get_user_model()


# class EventDanceStyleSerializer(serializers.ModelSerializer):
class DanceStyleSerializer(serializers.ModelSerializer):
    """Сериализатор данных танцевальных направлений."""

    class Meta:
        model = DanceStyle
        fields = ('id', 'name')


class EventSerializer(serializers.ModelSerializer):
    """Сериализатор данных о мероприятии."""

    # event_type = serializers.SlugRelatedField(slug_field='name', queryset=EventType.objects)
    organizer = serializers.ReadOnlyField(source='organizer.school.name')
    dance_styles = serializers.PrimaryKeyRelatedField(many=True, queryset=DanceStyle.objects)
    banner = Base64ImageField()

    class Meta:
        model = Event
        fields = (
            'id',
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
            'banner',
        )

    def to_representation(self, instance):
        self.fields['dance_styles'] = DanceStyleSerializer(many=True)
        self.fields['event_type'] = serializers.SlugRelatedField(slug_field='name', queryset=EventType.objects)
        return super().to_representation(instance)

    def create(self, validated_data: dict) -> Event:
        dance_styles = validated_data.pop('dance_styles')
        event = Event.objects.create(**validated_data)
        for dance_style in set(dance_styles):
            curent_dance_style = get_object_or_404(DanceStyle, name=dance_style)
            EventDanceStyle.objects.create(event=event, dance_style=curent_dance_style)
        return event

    def update(self, instance: Event, validated_data: dict) -> Event:
        dance_styles = validated_data.pop('dance_styles')
        event = super().update(instance, validated_data)
        for dance_style in set(dance_styles):
            curent_dance_style = get_object_or_404(DanceStyle, name=dance_style)
            EventDanceStyle.objects.create(event=event, dance_style=curent_dance_style)
        return event


class EventTypeSerializer(serializers.ModelSerializer):
    """Сериализатор данных разновидности мероприятий."""

    class Meta:
        model = EventType
        fields = ('id', 'name')
