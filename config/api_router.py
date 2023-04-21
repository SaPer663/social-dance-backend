from django.conf import settings
from rest_framework.routers import DefaultRouter, SimpleRouter

from apps.events.views import DanceStyleViewSet, EventTypeViewSet, EventViewSet
from apps.users.api.views import UserViewSet

if settings.DEBUG:
    router = DefaultRouter()
else:
    router = SimpleRouter()

router.register('users', UserViewSet)
router.register(r'events', EventViewSet)
router.register(r'dances', DanceStyleViewSet)
router.register(r'event_types', EventTypeViewSet)


app_name = 'api'
urlpatterns = router.urls
