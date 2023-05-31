from datetime import datetime

from apps.events.models import Event
from config import celery_app


@celery_app.task
def util_event():
    now = datetime.now().date()
    events_to_utilize = Event.objects.filter(end_date__lt=now, is_active=True)

    for event in events_to_utilize:
        event.is_active = False
        event.save()
