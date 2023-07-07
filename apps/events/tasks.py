from datetime import datetime

from django.core.files.storage import default_storage
from django.db.models import Q

from apps.events.models import Event
from config import celery_app


@celery_app.task
def util_event():
    """Изменяет статус мероприятия на не активное на следующие сутки после его проведения."""
    now = datetime.now().date()
    events_to_utilize = Event.objects.filter(
        Q(start_date__lt=now, is_active=True, end_date=None) | Q(end_date__lt=now, is_active=True)
    )

    for event in events_to_utilize:
        event.is_active = False
        event.save()
        if event.banner and default_storage.exists(event.banner.name):
            default_storage.delete(event.banner.name)
