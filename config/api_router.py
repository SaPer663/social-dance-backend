from django.conf import settings
from django.urls import include, path
from rest_framework.routers import DefaultRouter, SimpleRouter

from apps.events.views import DanceStyleViewSet, EventTypeViewSet, EventViewSet
from apps.users.api.views import reset_password, reset_password_confirm, user_data

if settings.DEBUG:
    router = DefaultRouter()
else:
    router = SimpleRouter()

router.register(r'events', EventViewSet)
router.register(r'dances', DanceStyleViewSet)
router.register(r'event_types', EventTypeViewSet)


app_name = 'api'
urlpatterns = [
    path('users/me/', user_data),
    path('users/reset_password/', reset_password),
    path('users/reset_password_confirm/', reset_password_confirm),
    path('auth/', include('djoser.urls.jwt')),
    path('', include(router.urls)),
]
