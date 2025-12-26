
from django.contrib import admin
from django.urls import path, include
from api import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('singers', views.SingerViewSet, basename='singer')
router.register('songs', views.SongViewSet, basename='song')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),  # Include the router URLs
    path('auth/', include('rest_framework.urls', namespace='rest_framework'))  # For browsable API login/logout
]
